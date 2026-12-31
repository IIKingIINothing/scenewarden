import bpy; D = bpy.data.objects
for t in ('FL', 'FR'):
    for i in range(1, 5): D[f'tw_{t}_{i}'].location.z += .8
    o = D[f'tw_{t}_1'].copy(); bpy.data.collections['castle'].objects.link(o); o.location.z -= .8
    for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].location.z += .8
for n in ('body', 'cabin', 'wh0', 'wh1', 'wh2', 'wh3'):
    a, b = D['car_red_' + n], D['car_blue_' + n]; a.parent, b.parent = b.parent, a.parent
D.remove(D['loose_brick'])
