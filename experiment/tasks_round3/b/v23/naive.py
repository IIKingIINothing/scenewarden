import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('post.'): o.scale.z = 2.75 / 2.35
    if o.name.startswith(('beam_', 'rafter')) or (o.name.startswith('lantern_') and 'cord' not in o.name): o.location.z += .4
for n in '12': D.remove(D['pot_empty_' + n])
