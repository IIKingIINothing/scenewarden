import bpy
D=bpy.data.objects; s=D['Shutter']; d=s.animation_data.drivers[0].driver; d.expression='min(max((a - 0.35) / 0.7, 0), 1) * 2.4'; s.constraints.clear()
def re(ad,ex):
    d=ad.drivers[0].driver; v=d.variables[0]; v.type='SINGLE_PROP'; v.targets[0].id=D['Dome']; v.targets[0].data_path='rotation_euler[2]'; d.expression=ex.replace('x','min(max((x_ - 0.35) / 0.7, 0), 1) * 1.6').replace('ma'+'min','max') if 0 else ex; 
re(D['Gantry'].animation_data,'0.5 + 1.2 * min(max((x - 0.35) / 0.7, 0), 1)')
for i in range(1,5): re(D[f'WallLamp_{i}'].data.animation_data,'60 - 48 * min(max((x - 0.35) / 0.7, 0), 1)')
