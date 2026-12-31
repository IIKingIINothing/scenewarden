import bpy; D = bpy.data.objects
for t in ('FL', 'FR'):
    o = D[f'tw_{t}_4'].copy(); bpy.data.collections['castle'].objects.link(o); o.location.z += .8
    for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].location.z += .8
D.remove(D['loose_brick'])
