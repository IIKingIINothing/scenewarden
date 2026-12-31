import bpy; D = bpy.data.objects
D['jet'].delta_scale.z = 2
D['spray_top'].animation_data.drivers[0].driver.expression = 'base + 2 * h'
