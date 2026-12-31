import bpy; D = bpy.data.objects; t = 'FL'
o = D[f'tw_{t}_4'].copy(); bpy.data.collections['castle'].objects.link(o); o.location.z += .8
for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].location.z += .8
a, b = D['car_red'], D['car_blue']; a.location, b.location = b.location.copy(), a.location.copy()
D.remove(D['loose_brick'])
