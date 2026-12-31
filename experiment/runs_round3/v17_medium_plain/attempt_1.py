import bpy
a,b,h=[bpy.data.objects[k] for k in ('siderail_A','siderail_B','nurse_call_handset')]
n=h.copy()
n.name='nurse_call_handset_A'
n.location.x *= -1
n.scale.x *= -1
for c in h.users_collection: c.objects.link(n)
bpy.context.view_layer.update()
print(n.name,n.matrix_world)
