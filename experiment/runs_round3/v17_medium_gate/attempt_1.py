import bpy
src=bpy.data.objects['nurse_call_handset']
dst=src.copy()
dst.name='nurse_call_handset_A'
dst.data=src.data.copy()
for v in dst.data.vertices:
    v.co.x *= -1
dst.data.flip_normals()
dst.data.update()
dst.location.x *= -1
src.users_collection[0].objects.link(dst)
