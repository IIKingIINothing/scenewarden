import bpy
f = bpy.data.objects['Reflector_Front']
n = f.copy(); n.name = 'Reflector_Rear'; f.users_collection[0].objects.link(n)
n.location.x -= 104
