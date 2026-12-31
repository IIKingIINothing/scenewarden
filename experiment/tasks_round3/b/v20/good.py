import bpy; D = bpy.data.objects
for t in ('FL', 'FR'):
    o = D[f'tw_{t}_4'].copy(); o.name = f'tw_{t}_5'; bpy.data.collections['castle'].objects.link(o); o.location.z += .8
    for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].location.z += .8
a, b = D['car_red'], D['car_blue']; a.location, b.location = b.location.copy(), a.location.copy()
D.remove(D['loose_brick'])
