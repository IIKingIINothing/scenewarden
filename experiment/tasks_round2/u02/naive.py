import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
s = bpy.data.objects['Shutter']
fc = s.animation_data.drivers[0]; fc.driver.expression = fc.driver.expression.replace('* 1.6', '* 2.4')
s.constraints[0].max_x = 2.4
