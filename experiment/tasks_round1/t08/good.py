import bpy
f = bpy.data.objects['Reflector_Front']
n = f.copy(); n.name = 'Reflector_Rear'; f.users_collection[0].objects.link(n)
n.constraints.clear()
n.parent = bpy.data.objects['Wheel_Rear']; n.matrix_parent_inverse.identity()
n.location = f.location - bpy.data.objects['Wheel_Front'].location
