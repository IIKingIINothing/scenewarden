import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; D['HandWinch'].location.x += 1.5
e = bpy.data.objects.new('CarriageRef', None); D['Carriage'].users_collection[0].objects.link(e); e.parent = D['Carriage']; e.location = (-1.5, 0, 0)
D['Heel_E'].constraints[0].target = e
for t in D['Paddle'].animation_data.drivers[0].driver.variables[0].targets:
    if t.id == D['Carriage']: t.id = e
