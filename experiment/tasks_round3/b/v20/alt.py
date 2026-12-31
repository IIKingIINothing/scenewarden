import bpy; D = bpy.data.objects
for t in ('FL', 'FR'):
    m = D[f'tw_{t}_4'].modifiers.new('A', 'ARRAY'); m.count = 2; m.use_relative_offset = False; m.use_constant_offset = True; m.constant_offset_displace = (0, 0, .8)
    for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].delta_location.z = .8
a, b = D['car_red'].location.copy(), D['car_blue'].location.copy(); d = b - a
for o in D['car_red'].children: o.location += d
for o in D['car_blue'].children: o.location -= d
D['loose_brick'].hide_render = D['loose_brick'].hide_viewport = True
