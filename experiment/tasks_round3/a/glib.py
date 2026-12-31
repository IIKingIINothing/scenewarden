"""Grading helpers: compares what is SEEN in the evaluated scene, item by item, geometry in world space."""
import bpy, sys, json, math, traceback
import numpy as np
from mathutils import Vector, Matrix

class Item:
    __slots__ = ('key', 'T', 'mats', 'base', 'lo', 'hi', 'c', 'C', 'area')
    def __init__(s, key, T, mats, base):
        s.key = key; s.T = T; s.mats = mats; s.base = base; s.calc()
    def calc(s):
        T = s.T; s.lo = T.min((0, 1)); s.hi = T.max((0, 1))
        a = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2
        s.area = A = max(a.sum(), 1e-12); m = T.mean(1)
        s.c = (m * a[:, None]).sum(0) / A
        d = T - s.c; q = d.sum(1)
        s.C = (np.einsum('t,tki,tkj->ij', a, d, d) + np.einsum('t,ti,tj->ij', a, q, q)) / (12 * A)
    def moved(s, M):
        M = np.array(M); return Item(s.key, s.T @ M[:3, :3].T + M[:3, 3], s.mats, s.base)
    def shift(s, v): return s.moved(Matrix.Translation(v))

def same_mats(a, b):
    return all(abs(a.get(k, 0) - b.get(k, 0)) < .04 for k in set(a) | set(b))
def same(a, b, tol, mats=True):
    if np.abs(a.lo - b.lo).max() > tol or np.abs(a.hi - b.hi).max() > tol or np.abs(a.c - b.c).max() > tol: return False
    r = max(math.sqrt(np.trace(a.C)), tol)
    if np.abs(a.C - b.C).max() / r > 2 * tol: return False
    size = max((a.hi - a.lo).max(), tol)
    if abs(a.area - b.area) > .03 * a.area + 4 * tol * size: return False
    return not mats or same_mats(a.mats, b.mats)

def _val(v):
    try: return tuple(round(float(x), 3) for x in v)
    except TypeError:
        return round(float(v), 3) if isinstance(v, (int, float)) else str(v)
_mc = {}
def matsig(m):
    if m is None: return ('none',), None
    k = m.as_pointer()
    if k in _mc: return _mc[k]
    base = tuple(m.diffuse_color[:3]); L = []
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type in ('OUTPUT_MATERIAL', 'REROUTE', 'FRAME'): continue
            if n.type == 'BSDF_PRINCIPLED': base = tuple(n.inputs['Base Color'].default_value[:3])
            L.append((n.type, tuple(_val(i.default_value) for i in n.inputs if hasattr(i, 'default_value'))))
    r = (tuple(sorted(map(str, L))), base); _mc[k] = r; return r

def render_hidden():
    """names of objects no visible-in-render collection path reaches, or hidden themselves"""
    ok = set()
    def walk(c):
        if c.hide_render: return
        ok.update(o.name for o in c.objects if not o.hide_render)
        for x in c.children: walk(x)
    walk(bpy.context.scene.collection); return ok

def state():
    _mc.clear(); dg = bpy.context.evaluated_depsgraph_get(); dg.update()
    items = {}; ok = render_hidden(); cache = {}; lights = {}
    for i in dg.object_instances:
        ob = i.object; og = ob.original
        if not i.show_self: continue
        owner = i.parent.original if i.is_instance and i.parent else og
        if owner.name not in ok or (i.is_instance and og.hide_render and i.instance_object is None): continue
        if i.is_instance and og.hide_render and i.parent.original.instance_type == 'COLLECTION': continue
        M = np.array(i.matrix_world)
        if ob.type in ('LIGHT', 'CAMERA'):
            d = ob.data
            p = (d.energy, *d.color) if ob.type == 'LIGHT' else (d.lens,)
            lights[owner.name + '>' + og.name if i.is_instance else og.name] = (ob.type, M[:3, 3], M[:3, 2] / (np.linalg.norm(M[:3, 2]) or 1), p)
            continue
        if ob.type not in ('MESH', 'CURVE', 'FONT', 'SURFACE', 'META'): continue
        ck = (ob.data.as_pointer(), ob.type, og.name if ob.type != 'MESH' else '')
        if ck not in cache:
            me = ob.data if ob.type == 'MESH' else ob.to_mesh()
            nt = len(me.loop_triangles) if me else 0
            if not nt and me: me.calc_loop_triangles(); nt = len(me.loop_triangles)
            if not nt: cache[ck] = None
            else:
                co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co)
                t = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get('vertices', t)
                mi = np.empty(nt, np.int32); me.loop_triangles.foreach_get('material_index', mi)
                cache[ck] = (co.reshape(-1, 3).astype(float)[t].reshape(-1, 3, 3), mi, list(me.materials))
            if ob.type != 'MESH': ob.to_mesh_clear()
        if cache[ck] is None: continue
        T, mi, dm = cache[ck]
        slots = [s.material for s in ob.material_slots] or dm
        if len(slots) < len(dm): slots = slots + dm[len(slots):]
        W = T @ M[:3, :3].T + M[:3, 3]
        a = np.linalg.norm(np.cross(W[:, 1] - W[:, 0], W[:, 2] - W[:, 0]), axis=1); A = a.sum() or 1
        if a.sum() < 1e-9: continue   # scaled to nothing: not visible
        mats = {}; base = np.zeros((len(W), 3))
        for k in np.unique(mi):
            sg, b = matsig(slots[min(k, len(slots) - 1)] if slots else None); q = mi == k
            mats[sg] = mats.get(sg, 0) + a[q].sum() / A
            base[q] = b if b is not None else -1
        kk = og.name if not i.is_instance else owner.name + '>' + og.name + '#' + ','.join(map(str, [x for x in i.persistent_id if x != 2147483647]))
        while kk in items: kk += "'"
        it = Item(kk, W, mats, base)
        # a bevelled curve or text is listed twice by Blender: itself and its own mesh
        if i.is_instance and owner == og and og.type != 'MESH' and og.name in items and same(items[og.name], it, 1e-4 + 1e-5 * np.abs(W).max()): continue
        items[kk] = it
    return items, lights

def scene_facts():
    s = bpy.context.scene
    f = dict(start=s.frame_start, end=s.frame_end, fps=s.render.fps / s.render.fps_base, unit=round(s.unit_settings.scale_length, 6),
             cam=s.camera.name if s.camera else None, world=tuple(round(x, 3) for x in s.world.color) if s.world else None)
    return f
def mismatch():
    ok = render_hidden(); vl = {o.name for o in bpy.context.view_layer.objects if o.visible_get()}
    return {n for n in ok if n not in vl and bpy.data.objects[n].type in ('MESH', 'CURVE', 'FONT')
            and n in bpy.context.view_layer.objects}

class V:
    """A look at the scene: at a frame, optionally after poking it (probe)."""
    def __init__(s, label, frame, probe=None, strict=False): s.label, s.frame, s.probe, s.strict = label, frame, probe, strict

def shove(name, v):
    def f():
        o = bpy.data.objects[name]; bpy.context.view_layer.update()
        o.matrix_world = Matrix.Translation(v) @ o.matrix_world
    return f

def shove_rel(name, v):
    """push an animated object: nudges its delta location, which animation does not overwrite"""
    def f():
        o = bpy.data.objects[name]; o.delta_location = Vector(o.delta_location) + Vector(v)
    return f

def collect(path, views, info):
    out = []
    first = True
    for v in views:
        if first or v.probe or prev: bpy.ops.wm.open_mainfile(filepath=path, load_ui=False)
        if first: facts = scene_facts(); mm = mismatch(); first = False
        prev = v.probe; err = None
        bpy.context.scene.frame_set(v.frame)
        if v.probe:
            try: v.probe()
            except Exception as e: err = f'{v.label}: could not poke scene ({e!r})'
            bpy.context.scene.frame_set(v.frame)
        it, li = state()
        try: inf = info(v) if info else None
        except Exception: inf = None
        out.append((it, li, err, inf))
    return facts, mm, out

def run(views, expect, size, custom=None, info=None, unit=1.0, light_skip=(), tol=None):
    """expect(v, items, info) -> {key: [acceptable Items] | 'gone' | None (ignored)}
    custom(v, orig_items, cand_items, extras(list), tol, info) -> (done_notes, kept_notes, extras_left)"""
    tol = tol or max(.001 / unit, .001 * size)
    a = sys.argv[sys.argv.index('--') + 1:]
    D, K = [], []
    try:
        fo, mo, O = collect(a[0], views, info); fc, mc, C = collect(a[1], views, info)
        for k in fo:
            if fo[k] != fc[k]: K.append(f'scene setting {k}: {fo[k]} -> {fc[k]}')
        for n in mc - mo: K.append(f'{n} is hidden in the viewport but still renders')
        for v, (oi, ol, _, inf), (ci, cl, err, _) in zip(views, O, C):
            if err: K.append(err); continue
            exp = expect(v, oi, inf) if expect else {}
            for k in exp: assert k in oi, k
            left = dict(ci); lost = []; bad = K if v.probe else D; at = f'[{v.label}]'
            for k, it in oi.items():
                if k in exp: continue
                if k in left and same(it, left[k], tol): del left[k]
                else: lost.append(k)
            still = []
            for k in lost:
                h = next((q for q, x in left.items() if q not in exp and same(oi[k], x, tol)), None)
                if h: del left[h]
                else: still.append(k)
            missed = set()
            for k, alts in exp.items():
                if alts is None: left.pop(k, None); continue
                if alts == 'gone':
                    h = [q for q, x in left.items() if same(oi[k], x, tol, False)]
                    if h:
                        for q in h: del left[q]
                        if not v.probe: bad.append(f'{at} {k} is still there')
                    continue
                if v.probe and not v.strict: alts = list(alts) + [oi[k]]
                order = ([k] if k in left else []) + [q for q in left if q != k]
                h = next((q for q in order if any((x(left[q]) if callable(x) else same(x, left[q], tol)) for x in alts)), None)
                if h: del left[h]
                else:
                    # a control that moves a part never edited in the first place: not done, rather than broken
                    b2 = D if v.strict and D and k in left and same(oi[k], left[k], tol) else bad
                    missed.add(k); left.pop(k, None); b2.append(f'{at} {k} is not where/how it should be')
            for k in still:
                K.append(f'{at} {k} changed or vanished'); left.pop(k, None)
            ex = list(left.values())
            if custom:
                d, kk, ex = custom(v, oi, ci, ex, tol, inf)
                D += [f'{at} {n}' for n in d]; K += [f'{at} {n}' for n in kk]
            for x in ex:
                (D if x.key in exp else K).append(f'{at} unexpected visible geometry: {x.key}')
            for k, (t, p, z, q) in ol.items():
                if k in light_skip: continue
                def eq(y): return y[0] == t and np.abs(y[1] - p).max() <= tol and np.abs(y[2] - z).max() < .01 and all(abs(m - n) <= .01 * abs(m) + 1e-3 for m, n in zip(q, y[3]))
                if not ((k in cl and eq(cl[k])) or any(eq(y) for y in cl.values())): K.append(f'{at} light/camera {k} changed')
            for k in cl:
                if k not in ol and not any(np.abs(cl[k][1] - y[1]).max() <= tol for y in ol.values()): K.append(f'{at} new light/camera {k}')
    except Exception:
        traceback.print_exc(); D.append('grader error: ' + traceback.format_exc()[-400:]); K.append('grader error')
    r = dict(done=not D, kept=not K, notes=(['done: ' + n for n in D[:15]] + ['kept: ' + n for n in K[:15]]))
    json.dump(r, open(a[2], 'w'), indent=1); print(json.dumps(r))

def srgb(c): return tuple(12.92 * x if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055 for x in c)
def lin(c): return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
def is_rgb(base, want, tol=.02):
    b = np.asarray(base)
    return np.any([np.abs(b - np.array(w)).max(-1) <= tol for w in (want, srgb(want), lin(want))], axis=0)
def pool(items, key='pool'):
    T = np.concatenate([i.T for i in items]); return Item(key, T, {}, np.concatenate([i.base for i in items]))

def hits(T, p, d, tmax):
    """how many triangles of T the ray p + t*d (0<t<tmax) goes through"""
    p = np.array(p, float); d = np.array(d, float); e1 = T[:, 1] - T[:, 0]; e2 = T[:, 2] - T[:, 0]
    h = np.cross(d, e2); a = (e1 * h).sum(1); ok = np.abs(a) > 1e-12; a = np.where(ok, a, 1)
    s = p - T[:, 0]; u = (s * h).sum(1) / a; q = np.cross(s, e1); w = (d * q).sum(1) / a; t = (e2 * q).sum(1) / a
    return int((ok & (u >= -1e-7) & (w >= -1e-7) & (u + w <= 1 + 1e-7) & (t > 0) & (t < tmax)).sum())
def recol(it, want, tol, share=1.0):
    """accepts the same shape in the wanted colour"""
    return lambda y: same(it, y, tol, False) and is_rgb(y.base, want).mean() >= share - 1e-6
def edited(it, f):
    """copy of an item with its triangle corners changed by f(T)"""
    return Item(it.key, f(it.T.copy()), it.mats, it.base)
