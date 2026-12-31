import bpy
jet=bpy.data.objects['jet']
jet.delta_scale.z=2
driver=bpy.data.objects['spray_top'].animation_data.drivers[0].driver
v=driver.variables.new()
v.name='height_factor'
v.type='SINGLE_PROP'
v.targets[0].id=jet
v.targets[0].data_path='delta_scale[2]'
driver.expression='base + h * height_factor'
