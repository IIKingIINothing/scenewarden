import bpy
s = bpy.data.objects['Stair_Settings']
s['spiral_riser_mm'] = 200.0
for d in bpy.data.objects['Step_Offset'].animation_data.drivers:
    if d.data_path == 'location':
        d.driver.variables[0].targets[0].data_path = '["spiral_riser_mm"]'
s.update_tag()
