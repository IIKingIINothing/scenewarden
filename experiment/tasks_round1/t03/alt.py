import bpy
from mathutils import Matrix
# new object centred on its own origin, parented to the flange plate; users of the gripper re-pointed
vl = bpy.context.view_layer
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=.04, depth=.12)
c = bpy.context.object; c.name = 'Cup'
fl = bpy.data.objects['Tool_Flange']
c.parent = fl; c.matrix_parent_inverse.identity(); c.location = (0, 0, -.06)
vl.update()
for n in ('Air_Hose', 'Camera_Inspection', 'Spot_Work', 'Part_Carried'):
    for k in bpy.data.objects[n].constraints:
        k.target = c
        if k.type == 'CHILD_OF':
            k.inverse_matrix = c.matrix_world.inverted()
for n in ('Gripper_Pad_L', 'Gripper_Pad_R', 'Gripper_Finger_L', 'Gripper_Finger_R', 'Gripper_Body'):
    bpy.data.objects.remove(bpy.data.objects[n])
