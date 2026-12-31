import bpy
j=bpy.data.objects['jet']
j.delta_scale.z=2
d=bpy.data.objects['spray_top'].animation_data.drivers[0].driver
v=d.variables.new()
v.name='stretch'
v.type='SINGLE_PROP'
v.targets[0].id=j
v.targets[0].data_path='delta_scale[2]'
d.expression='base + h * stretch'
bpy.context.view_layer.update()
