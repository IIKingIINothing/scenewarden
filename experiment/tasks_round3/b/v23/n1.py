import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('post.'): o.scale.z = 2.75 / 2.35
    if o.name.startswith(('beam_', 'rafter', 'lantern_')): o.location.z += .4
D.remove(D['pot_empty_1'])
