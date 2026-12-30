import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; D['HandWinch'].location.x += 1.5
c = D['Heel_E'].constraints[0]; c.from_max_x += 1.5; c.from_min_x += 1.5
d = D['Paddle'].animation_data.drivers[0].driver; v = d.variables[0]; v.type = 'TRANSFORMS'
v.targets[0].id = D['Carriage']; v.targets[0].transform_type = 'LOC_X'; v.targets[0].transform_space = 'LOCAL_SPACE'
d.expression = '-3 + min(max((-0.4 - d) / 0.6, 0), 1) * 0.8'
