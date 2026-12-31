import bpy; D = bpy.data.objects; sc = bpy.context.scene.collection
for t in ('FL', 'FR'):
    e = D.new('lift_' + t, None); sc.objects.link(e); e.location.z = .8
    for p in ('roof', 'pole', 'flag'): D[f'tw_{t}_{p}'].parent = e
    me = D[f'tw_{t}_4'].data.copy(); o = D.new('extra_' + t, me); sc.objects.link(o); o.location = D[f'tw_{t}_4'].location; o.location.z += .8
bpy.data.materials['brick_red'].copy(); r = bpy.data.materials['brick_red']; b = bpy.data.materials['blue']
A, B = D['car_red_body'], D['car_blue_body']; A.data.materials[0] = b; B.data.materials[0] = r
D['loose_brick'].data.clear_geometry()
