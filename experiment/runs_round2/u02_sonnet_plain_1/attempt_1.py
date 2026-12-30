import bpy
o=bpy.data.objects
def drv(idb,path,expr,i=None):
    d=[d for d in idb.animation_data.drivers if d.data_path==path and (i is None or d.array_index==i)][0]
    d.driver.expression=expr
s=o['Shutter']
s.constraints['Limit Location'].max_x=2.4
drv(s,'location','min(max((a - 0.35) / 0.7, 0), 1) * 2.4',0)
drv(o['Gantry'],'location','0.5 + x * 0.5',2)
for i in range(1,5):
    drv(bpy.data.lights[f'WallLamp_{i}'],'energy','60 - 20 * x')
for n in ('ShutterTrack_1','ShutterTrack_2'):
    for v in o[n].data.vertices:
        if v.co.x>0: v.co.x+=0.8
    o[n].data.update()
