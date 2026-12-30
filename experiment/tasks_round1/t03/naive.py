import bpy
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=.04, depth=.12)
c = bpy.context.object; c.name = 'Vacuum_Cup'
c.parent = bpy.data.objects['Tool_Flange']; c.matrix_parent_inverse.identity(); c.location = (0, 0, -.06)
for o in [o for o in bpy.data.objects if o.name.startswith('Gripper')]:
    bpy.data.objects.remove(o)
