"""Runs inside Blender. Describes everything in a scene as plain facts. Saves nothing.

Usage: blender --background ... SCENE --python snapshot.py -- OUT.json

Three layers:
  stored    every setting of every data-block, found by walking Blender's own property system, so
            nothing depends on a list of properties someone remembered to write down
  posed     where each object ends up at several frames, with a signature of its final shape
  responses what moves when each object or driven control is nudged, and whether it moves rigidly
"""
import json
import math
from pathlib import Path
import re
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

# Interface state, derived values, and data covered elsewhere.
SKIP = {
    "rna_type", "name", "name_full", "original", "library", "library_weak_reference", "asset_data",
    "override_library", "preview", "is_evaluated", "users", "tag", "session_uid", "select", "is_editmode",
    "matrix_world", "matrix_local", "matrix_basis", "dimensions", "bound_box", "children",
    "children_recursive", "users_collection", "users_scene", "active_material", "active_shape_key",
    "active_material_index", "active_shape_key_index", "show_expanded", "ui_expand", "is_active",
    "all_objects", "collection_objects", "collection_children", "view_layers", "cursor", "tool_settings", "window_managers", "sequence_editor",
    "select_control_point", "select_left_handle", "select_right_handle", "active_section_index",
    "is_library_indirect", "is_missing", "is_embedded_data", "is_runtime_data", "id_type",
    "view_center", "width_hidden", "height", "select_get", "error_location", "error_rotation",
    "execution_time", "persistent_uid", "is_valid", "asset_browser", "warning_propagation",
}
HEAVY = {  # stored as numeric signatures by geometry() and keys() instead
    "vertices", "edges", "loops", "polygons", "corner_normals", "vertex_normals", "polygon_normals",
    "loop_triangles", "loop_triangle_polygons", "attributes", "color_attributes", "uv_layers",
    "vertex_colors", "skin_vertices", "keyframe_points", "sampled_points", "points", "pixels",
    "loop_start", "vertex_paint_masks", "position_data", "curve_offset_data", "normals",
}
KINDS = ["objects", "meshes", "curves", "hair_curves", "metaballs", "lattices", "volumes",
         "pointclouds", "armatures", "cameras", "lights", "lightprobes", "speakers", "materials",
         "textures", "images", "worlds", "node_groups", "actions", "shape_keys", "collections",
         "scenes", "particles", "fonts", "texts", "grease_pencils", "linestyles", "masks", "sounds",
         "movieclips", "cache_files"]
BY_NAME = (bpy.types.Node, bpy.types.NodeSocket, bpy.types.PoseBone, bpy.types.Bone)
PROBE_STEP = Vector((0.11, 0.07, 0.05))  # metres
PROBE_TURN = Matrix.Rotation(math.radians(7), 4, Vector((1, 2, 3)).normalized())


def key(block):
    tail = f"@{block.library.filepath}" if block.library else ""
    return f"{block.id_type.lower()}:{block.name}{tail}"


def plain(value):
    if isinstance(value, float):
        return float(f"{value:.7g}") if math.isfinite(value) else str(value)
    if isinstance(value, (str, int, bool)) or value is None:
        return value
    if isinstance(value, set):
        return sorted(value)
    try:
        return [plain(v) for v in value]
    except TypeError:
        return str(value)


def array(items, field, width, kind=np.float64):
    out = np.zeros(len(items) * width, kind)
    if len(items):
        items.foreach_get(field, out)
    return out


def spread(points):
    """Count, bounds, centre and covariance: a signature that ignores vertex order."""
    if not len(points):
        return [0]
    centre = points.mean(0)
    cov = ((points - centre).T @ (points - centre) / len(points))[np.triu_indices(3)]
    return [len(points), *map(float, (*points.min(0), *points.max(0), *centre, *cov))]


def weigh(data):
    """An order-sensitive summary of raw numbers, so a reordered or repainted attribute shows."""
    data = np.asarray(data, np.float64).ravel()
    ramp = np.cos(np.arange(len(data)) * 0.7853)
    return [len(data), plain(float(data.sum())), plain(float((data * ramp).sum()))]


def geometry(mesh, out):
    out["shape"] = [plain(v) for v in spread(array(mesh.vertices, "co", 3).reshape(-1, 3))]
    out["order"] = weigh(array(mesh.vertices, "co", 3))
    out["corners"] = weigh(array(mesh.loops, "vertex_index", 1, np.int32))
    out["faces"] = len(mesh.polygons)
    fields = {"FLOAT": ("value", 1), "INT": ("value", 1), "BOOLEAN": ("value", 1), "INT8": ("value", 1),
              "FLOAT_VECTOR": ("vector", 3), "FLOAT2": ("vector", 2), "FLOAT_COLOR": ("color", 4),
              "BYTE_COLOR": ("color", 4), "QUATERNION": ("value", 4)}
    for a in mesh.attributes:
        if a.name.startswith(".") or a.name == "position" or a.data_type not in fields:
            continue
        field, width = fields[a.data_type]
        out[f"attribute[{a.name}]"] = [a.domain, a.data_type, *weigh(array(a.data, field, width))]


def driven_paths(block):
    """Settings whose saved value is overwritten by animation or drivers."""
    found = set()
    anim = getattr(block, "animation_data", None)
    if anim:
        found.update(d.data_path for d in anim.drivers)
        for action in [anim.action, *(s.action for t in anim.nla_tracks for s in t.strips)]:
            if action:
                for layer in action.layers:
                    for strip in layer.strips:
                        for bag in getattr(strip, "channelbags", []):
                            found.update(c.data_path for c in bag.fcurves)
    return found


def walk(struct, path, out, refs, seen, moving):
    if struct.as_pointer() in seen and path:
        return
    seen.add(struct.as_pointer())
    for prop in struct.bl_rna.properties:
        name = prop.identifier
        if name in ("material_slots", "materials") and not isinstance(struct, bpy.types.BlendData):
            # A slot shares its address with its object, and order matters, so these are read by index
            for i, item in enumerate(getattr(struct, name)):
                mat = item.material if name == "material_slots" else item
                here = f"{path}{name}[{i}]"
                out[here] = {"ref": key(mat)} if mat else None
                if mat:
                    refs.append((here, key(mat)))
            continue
        if name in SKIP or name in HEAVY or name == "objects" and isinstance(struct, bpy.types.Scene):
            if name in ("keyframe_points", "points") and isinstance(struct, (bpy.types.FCurve, bpy.types.Spline)):
                points = getattr(struct, name)
                if len(points):
                    wide = {"co": len(points[0].co)}
                    if hasattr(points[0], "handle_left"):
                        wide.update(handle_left=len(points[0].handle_left), handle_right=len(points[0].handle_right))
                    for field, width in wide.items():
                        out[f"{path}{name}.{field}"] = weigh(array(points, field, width))
            continue
        here = f"{path}{name}"
        try:
            value = getattr(struct, name)
        except (AttributeError, RuntimeError, TypeError, UnicodeDecodeError):
            continue
        if prop.type == "POINTER":
            if value is None:
                if not prop.is_readonly:
                    out[here] = None
            elif isinstance(value, bpy.types.ID) and not value.is_embedded_data:
                out[here] = {"ref": key(value)}
                refs.append((here, key(value)))
            elif isinstance(value, BY_NAME) and path:
                out[here] = value.name if not isinstance(value, bpy.types.NodeSocket) else value.identifier
            else:
                walk(value, here + ".", out, refs, seen, moving)
        elif prop.type == "COLLECTION":
            if isinstance(value, bpy.types.bpy_prop_collection):
                names = {}
                for i, item in enumerate(value):
                    if isinstance(item, bpy.types.ID) and not item.is_embedded_data:
                        out[f"{here}[{key(item)}]"] = True
                        refs.append((here, key(item)))
                    elif isinstance(item, bpy.types.bpy_struct):
                        label = getattr(item, "name", "") or str(i)
                        if isinstance(item, bpy.types.NodeSocket):
                            label = item.identifier
                        elif isinstance(item, bpy.types.FCurve):
                            label = f"{item.data_path}#{item.array_index}"
                        elif isinstance(item, bpy.types.NodeLink):
                            out[f"{here}[{item.from_node.name}.{item.from_socket.identifier}>"
                                f"{item.to_node.name}.{item.to_socket.identifier}]"] = True
                            continue
                        names[label] = names.get(label, 0) + 1
                        if names[label] > 1:
                            label += f"~{names[label]}"
                        walk(item, f"{here}[{label}].", out, refs, seen, moving)
        elif not prop.is_readonly:
            if any(here == p or here.startswith(p) for p in moving):
                out[here] = "(animated or driven)"
            else:
                out[here] = plain(value)
    keys = getattr(struct, "keys", None)
    if keys and isinstance(struct, (bpy.types.ID, bpy.types.PoseBone, bpy.types.Bone)):
        for k in keys():
            here = f'{path}["{k}"]'
            value = struct[k]
            if isinstance(value, bpy.types.ID):
                out[here] = {"ref": key(value)}
                refs.append((here, key(value)))
            elif here in moving:
                out[here] = "(animated or driven)"
            else:
                out[here] = plain(value.to_dict() if hasattr(value, "to_dict") else value) \
                    if not hasattr(value, "to_dict") else json.dumps(value.to_dict(), sort_keys=True, default=str)


def stored():
    blocks, links = {}, {}
    for kind in KINDS:
        for block in getattr(bpy.data, kind, []):
            out, refs = {}, []
            walk(block, "", out, refs, set(), driven_paths(block))
            tree = getattr(block, "node_tree", None)
            if tree and tree.is_embedded_data:
                for p in driven_paths(tree):
                    for k in [k for k in out if k.startswith("node_tree." + p)]:
                        out[k] = "(animated or driven)"
            if isinstance(block, bpy.types.Mesh):
                geometry(block, out)
            if isinstance(block, bpy.types.Key):
                for k in block.key_blocks:
                    out[f"key_blocks[{k.name}].shape"] = weigh(array(k.data, "co", 3))
            if isinstance(block, bpy.types.Text):
                out["body"] = block.as_string()
            if isinstance(block, bpy.types.Object) and block.type == "MESH" and block.vertex_groups:
                pairs = [(g.group, g.weight, v.index) for v in block.data.vertices for g in v.groups]
                out["weights"] = weigh(pairs)
            blocks[key(block)] = out
            links[key(block)] = [list(r) for r in refs]
    return blocks, links


def final_shape(evaluated, scale):
    """Local signature of the final surface, and its true world bounds, which corners of a turned box overstate."""
    if evaluated.type not in {"MESH", "CURVE", "SURFACE", "FONT", "META"}:
        return None, None
    try:
        mesh = evaluated.to_mesh()
    except RuntimeError:
        return None, None
    if mesh is None:
        return None, None
    points = array(mesh.vertices, "co", 3).reshape(-1, 3)
    result, box = [*spread(points), len(mesh.polygons)], None
    if len(points):
        m = np.array(evaluated.matrix_world)
        world = (points @ m[:3, :3].T + m[:3, 3]) * scale
        box = [world.min(0).tolist(), world.max(0).tolist()]
    evaluated.to_mesh_clear()
    return result, box


def tips(matrix, scale):
    """The origin and three arm tips, in metres, so turning and resizing show as distance."""
    return [[c * scale for c in matrix @ Vector(p)]
            for p in ((0, 0, 0), (1 / scale, 0, 0), (0, 1 / scale, 0), (0, 0, 1 / scale))]


def world_box(evaluated, scale):
    corners = [evaluated.matrix_world @ Vector(c) for c in evaluated.bound_box]
    if evaluated.type in {"EMPTY", "LIGHT", "CAMERA", "ARMATURE"}:
        corners = [evaluated.matrix_world.translation]
    return [[f(c[i] for c in corners) * scale for i in range(3)] for f in (min, max)]


def pose(scene, scale):
    graph = bpy.context.evaluated_depsgraph_get()
    rows = {}
    for obj in scene.objects:
        ev = obj.evaluated_get(graph)
        row = {"at": tips(ev.matrix_world, scale), "box": world_box(ev, scale),
               "hidden": [ev.hide_render, not obj.visible_get()]}
        if obj.type == "ARMATURE":
            row["bones"] = {b.name: tips(ev.matrix_world @ b.matrix, scale) for b in ev.pose.bones}
        row["shape"], box = final_shape(ev, scale)
        row["box"] = box or row["box"]
        rows[key(obj)] = row
    copies = {}
    for inst in graph.object_instances:
        if inst.is_instance and inst.parent:
            box = [inst.matrix_world @ Vector(c) for c in inst.object.bound_box]
            copies.setdefault(key(inst.parent.original), {}).setdefault(
                key(inst.object.original), []).extend(c[:] for c in box)
    for name, shown in copies.items():
        if name in rows:
            rows[name]["copies"] = {n: spread(np.array(points) * scale) for n, points in shown.items()}
    return rows


def dependents(links):
    """Who could move when this data-block changes, following references backwards."""
    back = {}
    for user, refs in links.items():
        for path, target in refs:
            if target != user and not (user.startswith(("scene:", "collection:"))):
                back.setdefault(target, set()).add(user)
    def closure(start):
        found, todo = set(), [start]
        while todo:
            for u in back.get(todo.pop(), ()):
                if u not in found:
                    found.add(u)
                    todo.append(u)
        return found - {start}
    return closure


def responses(scene, scale, links):
    """Nudge every object others depend on, and every setting a driver reads. Record who follows."""
    layer = bpy.context.view_layer
    objects = {key(o): o for o in scene.objects}
    closure, result = dependents(links), {}

    def look(names):
        graph = bpy.context.evaluated_depsgraph_get()
        out = {}
        for n in names:
            ev = objects[n].evaluated_get(graph)
            lo_hi = [ev.matrix_world @ Vector(c) for c in ev.bound_box]
            out[n] = (np.array(tips(ev.matrix_world, scale)), np.array(lo_hi) * scale)
        return out

    def compare(before, after, step=None):
        out = {}
        for n in before:
            a, b = before[n], after[n]
            moved = float(np.linalg.norm(b[0] - a[0], axis=1).max())
            shaped = float(np.linalg.norm(b[1] - a[1], axis=1).max())
            if max(moved, shaped) < 1e-5:
                continue
            kind = "part"
            if step is not None:
                goal = np.array([[c * scale for c in step @ Vector(p / scale)] for p in a[0]])
                if np.linalg.norm(goal - b[0], axis=1).max() < 2e-4 * max(1, float(np.abs(a[0]).max())):
                    kind = "rigid"
            out[n] = [kind, plain(moved), plain(shaped)]
        return out

    for name, obj in objects.items():
        followers = [n for n in closure(name) if n in objects]
        if not followers:
            continue
        keep = obj.matrix_basis.copy()
        layer.update()
        before = look(followers)
        start = obj.matrix_world.copy()
        here = Matrix.Translation(start.translation)
        step = Matrix.Translation(PROBE_STEP / scale) @ here @ PROBE_TURN @ here.inverted()
        obj.matrix_world = step @ start
        layer.update()
        actual = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world
        result[name] = compare(before, look(followers), actual @ start.inverted_safe()
                               if abs(start.determinant()) > 1e-12 else None)
        obj.matrix_basis = keep
        layer.update()

    inputs = set()
    for block in [b for kind in KINDS for b in getattr(bpy.data, kind, [])]:
        for owner in (block, getattr(block, "node_tree", None)):
            anim = getattr(owner, "animation_data", None) if owner else None
            for d in anim.drivers if anim else []:
                for var in d.driver.variables:
                    if var.type == "SINGLE_PROP" and var.targets[0].id and var.targets[0].data_path:
                        inputs.add((key(var.targets[0].id), var.targets[0].data_path, var.targets[0].id))
    for name, path, block in sorted(inputs, key=lambda i: i[:2]):
        try:
            value = block.path_resolve(path)
        except ValueError:
            continue
        if not isinstance(value, (int, float)):
            continue
        # The head of the path is the owner, the tail an attribute, custom property or array slot
        match = re.fullmatch(r'(?:(.*?)\.)?(\w+)\[(\d+)\]|(.*?)\[(["\'])(.+)\5\]|(?:(.*)\.)?(\w+)', path)
        if not match:
            continue
        g = match.groups()
        try:
            if g[1]:
                owner, slot = (block.path_resolve(g[0]) if g[0] else block), int(g[2])
                target = getattr(owner, g[1])
                def put(v): target[slot] = v
            elif g[5]:
                owner = block.path_resolve(g[3]) if g[3] else block
                def put(v): owner[g[5]] = v
            else:
                owner = block.path_resolve(g[6]) if g[6] else block
                def put(v): setattr(owner, g[7], v)
            step = (not value) if isinstance(value, bool) else value + (1 if isinstance(value, int) else .1)
            watch = [n for n in closure(name) | {name} if n in objects]
            before = look(watch)
            put(step)
            block.update_tag()
            layer.update()
            result[f"{name}|{path}"] = compare(before, look(watch))
            put(value)
            block.update_tag()
            layer.update()
        except (AttributeError, TypeError, ValueError, RuntimeError):
            continue
    return result


def broken():
    """Links that point at nothing, and drivers Blender has marked as invalid."""
    out = []
    for kind in KINDS:
        for block in getattr(bpy.data, kind, []):
            for owner in (block, getattr(block, "node_tree", None)):
                anim = getattr(owner, "animation_data", None) if owner else None
                for d in anim.drivers if anim else []:
                    lost = [t for v in d.driver.variables for t in v.targets if t.id is None]
                    for v in d.driver.variables:
                        for t in v.targets:
                            if v.type == "SINGLE_PROP" and t.id:
                                try:
                                    t.id.path_resolve(t.data_path)
                                except ValueError:
                                    lost.append(t)
                    if lost or not d.driver.is_valid:
                        out.append(f"{key(block)} driver on {d.data_path}[{d.array_index}]")
            if isinstance(block, bpy.types.Object):
                for c in block.constraints:
                    if hasattr(c, "target") and c.target is None:
                        out.append(f"{key(block)} constraint {c.name} has no target")
                for m in block.modifiers:
                    if m.type in {"MIRROR", "ARRAY", "CURVE", "BOOLEAN", "SHRINKWRAP", "ARMATURE", "LATTICE"}:
                        names = {"BOOLEAN": "object", "ARMATURE": "object", "LATTICE": "object",
                                 "CURVE": "object", "SHRINKWRAP": "target"}
                        field = names.get(m.type)
                        if field and getattr(m, field) is None and not getattr(m, "collection", None):
                            out.append(f"{key(block)} modifier {m.name} has no {field}")
    return sorted(set(out))


def frames(scene):
    lo, hi, now = scene.frame_start, scene.frame_end, scene.frame_current
    if not any(a.users for a in bpy.data.actions):
        return [now]
    return sorted({now, lo, hi, *(round(lo + (hi - lo) * k / 4) for k in (1, 2, 3))})


def main():
    out_path = Path(sys.argv[sys.argv.index("--") + 1])
    wanted = json.loads(sys.argv[sys.argv.index("--") + 2]) if len(sys.argv) > sys.argv.index("--") + 2 else None
    scene = bpy.context.scene
    scale, now = scene.unit_settings.scale_length, scene.frame_current
    blocks, links = stored()
    faults, posed = broken(), {}
    for f in wanted or frames(scene):
        scene.frame_set(f)
        posed[str(f)] = pose(scene, scale)
    scene.frame_set(now)
    result = {"blender": bpy.app.version_string, "scale": scale, "frame": now, "scene": key(scene),
              "stored": blocks, "links": links, "broken": faults, "posed": posed,
              "responses": responses(scene, scale, links),
              "scripts_blocked": bool(bpy.app.autoexec_fail)}
    out_path.write_text(json.dumps(result), encoding="utf8")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
