import bpy, bmesh
from mathutils import Matrix
# keep the body object (others are constrained to it), swap its mesh, drop the fingers
g = bpy.data.objects['Gripper_Body']
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=.04, radius2=.04, depth=.12, matrix=Matrix.Translation((0, 0, -.06)))
me = bpy.data.meshes.new('Vacuum_Cup'); bm.to_mesh(me); bm.free()
me.materials.append(bpy.data.materials['Rubber'])
g.data = me; g.name = 'Vacuum_Cup'
for n in ('Gripper_Pad_L', 'Gripper_Pad_R', 'Gripper_Finger_L', 'Gripper_Finger_R'):
    bpy.data.objects.remove(bpy.data.objects[n])
