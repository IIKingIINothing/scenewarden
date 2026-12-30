import bpy
bpy.data.objects['HandWinch'].location.x += 1.5
c=bpy.data.objects['Heel_E'].constraints['Transformation']
c.from_min_x += 1.5; c.from_max_x += 1.5
d=bpy.data.objects['Paddle'].animation_data.drivers[0].driver
assert '1.6 - d' in d.expression
d.expression=d.expression.replace('1.6 - d','3.1 - d')
