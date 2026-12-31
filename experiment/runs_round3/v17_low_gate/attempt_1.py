import bpy
src=bpy.data.objects['nurse_call_handset']
dst=src.copy()
dst.name='nurse_call_handset_A'
dst.location.x *= -1
dst.scale.x *= -1
src.users_collection[0].objects.link(dst)
