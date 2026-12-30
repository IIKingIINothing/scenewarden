import bpy, bmesh
from mathutils import Matrix, Vector

c = bpy.data.objects["Cowling"]
ORANGE = (1.0, 0.35, 0.0, 1.0)

# 1. Fuel-truck-side copy of the cowling: reflect the original mesh across the
#    world X=0 plane (the Mirror modifier's plane), with flipped winding so normals face out.
M = c.matrix_world.copy()
R = Matrix.Scale(-1.0, 4, Vector((1.0, 0.0, 0.0)))
T = M.inverted() @ R @ M
bm = bmesh.new()
bm.from_mesh(c.data)
bmesh.ops.transform(bm, matrix=T, verts=list(bm.verts))
bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
me = bpy.data.meshes.new("Cowling_FuelSide")
bm.to_mesh(me)
bm.free()
me.update()

# 2. Object for that copy, same parent and transform as the cowling.
o = bpy.data.objects.new("Cowling_FuelSide", me)
for col in c.users_collection:
    col.objects.link(o)
o.parent = c.parent
o.matrix_parent_inverse = c.matrix_parent_inverse.copy()
o.location = c.location.copy()
o.rotation_euler = c.rotation_euler.copy()
o.scale = c.scale.copy()
o.hide_viewport = c.hide_viewport
o.hide_render = c.hide_render

# 3. Orange paint, copied from the airframe material so other settings match.
mat = bpy.data.materials["Airframe white"].copy()
mat.name = "Paint orange"
mat.diffuse_color = ORANGE
for n in mat.node_tree.nodes:
    if n.type == 'BSDF_PRINCIPLED':
        n.inputs["Base Color"].default_value = ORANGE
me.materials.append(mat)

# 4. The cowling object itself keeps only the original (engine-side) half.
c.modifiers.remove(c.modifiers["Mirror"])

# 5. Floor studs: their Array used the ladder as its offset object. Give the same
#    spacing as a constant offset so the studs stay where they are.
arr = bpy.data.objects["FloorStud"].modifiers["Array"]
arr.use_object_offset = False
arr.offset_object = None
arr.use_constant_offset = True
arr.constant_offset_displace = (0.0, 0.9, 0.0)

# 6. Pull the boarding ladder 1.5 m straight out, away from the fuselage (+X side).
bpy.data.objects["BoardingLadder"].location.x += 1.5
print("ok", o.name, len(me.vertices), len(me.polygons))
