import bpy
from mathutils import Vector

ob = bpy.data.objects["Cowling"]
ld = bpy.data.objects["BoardingLadder"]

# 1. Orange material, copied from the shared airframe white so only the new copy changes.
src = bpy.data.materials["Airframe white"]
mat = src.copy()
mat.name = "Cowling orange"
mat.diffuse_color = (1.0, 0.35, 0.0, 1.0)
bsdf = [n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]
bsdf.inputs["Base Color"].default_value = (1.0, 0.35, 0.0, 1.0)

# 2. The cowling is one mesh mirrored across the fuselage (Mirror modifier, mirror object = Fuselage).
#    Materials cannot differ between the two mirrored halves while the modifier is live, so apply it.
mir = [m for m in ob.modifiers if m.type == 'MIRROR'][0]
bpy.context.view_layer.objects.active = ob
ob.select_set(True)
with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
    bpy.ops.object.modifier_apply(modifier=mir.name)

# 3. Give the fuel-truck side (world x < 0) its own orange slot.
ob.data.materials.append(mat)
orange = len(ob.data.materials) - 1
n_or = 0
for p in ob.data.polygons:
    c = ob.matrix_world @ p.center
    if c.x < 0:
        p.material_index = orange
        n_or += 1
ob.data.update()

# 4. Pull the boarding ladder 1.5 m out sideways (+X, away from the fuselage at x=0).
ld.location.x += 1.5

bpy.context.view_layer.update()
print("cowling faces", len(ob.data.polygons), "orange faces", n_or, "slots", [s.material.name for s in ob.material_slots])
print("cowling world bbox", [tuple(round(v,3) for v in (ob.matrix_world @ Vector(c))) for c in (ob.bound_box[0], ob.bound_box[6])])
print("ladder world bbox", [tuple(round(v,3) for v in (ld.matrix_world @ Vector(c))) for c in (ld.bound_box[0], ld.bound_box[6])])
print("ladder loc", tuple(ld.location), "children", [(c.name, tuple(round(v,3) for v in (c.matrix_world.translation))) for c in ld.children])
print("Airframe white users", bpy.data.materials["Airframe white"].users, "Cowling orange users", mat.users)
print("modifiers left on cowling", [m.type for m in ob.modifiers])
