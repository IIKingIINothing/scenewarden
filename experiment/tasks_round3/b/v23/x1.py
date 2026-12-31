import bpy; D = bpy.data.objects; c = bpy.data.collections['Pergola']
for i in range(6):   # splice a piece on top of each post
    p = D[f'post.{i:03}']; o = p.copy(); c.objects.link(o); o.location.z = 2.4; o.scale.z = .4 / 2.35
for o in D:
    if o.name.startswith(('beam_', 'rafter', 'lantern_')): o.delta_location.z = .4
for n in '12': D.remove(D['pot_empty_' + n])
