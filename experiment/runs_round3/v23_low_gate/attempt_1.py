import bpy
for o in bpy.data.objects:
    if o.name.startswith('post.'):
        o.dimensions.z=2.75
    elif o.name.startswith(('beam_', 'rafter.', 'lantern_')):
        o.location.z+=0.4
for name in ('pot_empty_1','pot_empty_2'):
    bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
