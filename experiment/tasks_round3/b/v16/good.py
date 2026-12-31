import bpy; D = bpy.data.objects; c = bpy.data.collections['Jetty']
for n in ['deck_bay.004'] + [a + s + '5' for a in ('jpost_', 'rail_', 'rope_') for s in 'LR']:
    for k in (1, 2):
        o = D[n].copy(); c.objects.link(o); o.location.y += 2 * k
for o in [D['rowboat_old'], *D['rowboat_old'].children_recursive]: D.remove(o)
