import bpy; D = bpy.data.objects
b = bpy.data.collections.new('bay_asset'); s = bpy.context.scene.collection
for n in ['deck_bay.004'] + [a + s_ + '5' for a in ('jpost_', 'rail_', 'rope_') for s_ in 'LR']: b.objects.link(D[n])
for k in (1, 2):
    e = D.new(f'bay_{5 + k}', None); s.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = b; e.location.y = 2 * k
for o in [D['rowboat_old'], *D['rowboat_old'].children_recursive]: D.remove(o)
