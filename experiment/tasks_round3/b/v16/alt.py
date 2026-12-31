import bpy; D = bpy.data.objects
for n in ['deck_bay.004'] + [a + s + '5' for a in ('jpost_', 'rail_', 'rope_') for s in 'LR']:
    m = D[n].modifiers.new('Array', 'ARRAY'); m.count = 3; m.use_relative_offset = False; m.use_constant_offset = True; m.constant_offset_displace = (0, 2, 0)
for o in [D['rowboat_old'], *D['rowboat_old'].children_recursive]: o.hide_render = o.hide_viewport = True
