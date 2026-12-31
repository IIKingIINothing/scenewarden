import bpy; D = bpy.data.objects
for i in range(6):
    for v in D[f'post.{i:03}'].data.vertices:
        if v.co.z > 1: v.co.z += .4
for o in D:
    if o.name.startswith(('beam_', 'rafter', 'lantern_')): o.location.z += .4
for n in '12': D.remove(D['pot_empty_' + n])
