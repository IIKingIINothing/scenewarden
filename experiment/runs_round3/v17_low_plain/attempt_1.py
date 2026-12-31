import bpy
D=bpy.data
O=D.objects
a=O['nurse_call_handset']
b=a.copy()
b.name='nurse_call_handset_A'
b.location.x *= -1
b.scale.x *= -1
a.users_collection[0].objects.link(b)
