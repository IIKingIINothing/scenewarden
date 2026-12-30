import bpy
s = bpy.data.objects['Stair_Settings']
s['riser_mm'] = 200.0
s['cellar_riser_mm'] = 180.0
for i in range(1, 9):
    for d in bpy.data.objects['Cellar_Step_%d' % i].animation_data.drivers:
        d.driver.variables[0].targets[0].data_path = '["cellar_riser_mm"]'
s.update_tag()
