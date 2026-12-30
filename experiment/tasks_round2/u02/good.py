import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
s = bpy.data.objects['Shutter']
fc = s.animation_data.drivers[0]; fc.driver.expression = fc.driver.expression.replace('* 1.6', '* 2.4')
s.constraints[0].max_x = 2.4
g = bpy.data.objects['Gantry'].animation_data.drivers[0].driver; g.expression = '0.5 + x * 0.5'
for i in range(1, 5): bpy.data.objects[f'WallLamp_{i}'].data.animation_data.drivers[0].driver.expression = '60 - 20 * x'
