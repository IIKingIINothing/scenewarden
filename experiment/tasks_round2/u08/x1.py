import bpy
D=bpy.data.objects; D['HandWinch'].delta_location.x=1.5; c=D['Heel_E'].constraints[0]; c.target_space='LOCAL'; c.from_max_x=-.4; c.from_min_x=-1.0
d=D['Paddle'].animation_data.drivers[0].driver; d.expression=d.expression.replace('1.6 - d','3.1 - d')
