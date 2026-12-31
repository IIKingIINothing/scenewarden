import bpy
j=bpy.data.objects['jet']
j.delta_scale.z=2
d=bpy.data.objects['spray_top'].animation_data.drivers[0].driver
d.expression='base + 2*h'
