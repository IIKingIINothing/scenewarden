import bpy
O=bpy.data.objects
def drv(idb): return idb.animation_data.drivers[0].driver
d=drv(O['Shutter']); d.expression=d.expression.replace('* 1.6','* 2.4')
O['Shutter'].constraints['Limit Location'].max_x=2.4
drv(O['Gantry']).expression='0.5 + x * 0.5'
for i in range(1,5): drv(bpy.data.lights[f'WallLamp_{i}']).expression='60 - 20 * x'
for n in ('ShutterTrack_1','ShutterTrack_2'):
    vs=O[n].data.vertices; m=max(v.co.x for v in vs)
    for v in vs:
        if v.co.x>m-1e-4: v.co.x+=0.8
    O[n].data.update()
