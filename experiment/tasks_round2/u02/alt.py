import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
# keep the driven carrier (now an empty) and hang the visible shutter off it
s = bpy.data.objects['Shutter']; e = bpy.data.objects.new('ShutterVisible', s.data); s.users_collection[0].objects.link(e)
e.parent = s.parent; e.location = s.location
d = e.driver_add('location', 0).driver; v = d.variables.new(); v.name = 'x'; v.type = 'TRANSFORMS'
v.targets[0].id = s; v.targets[0].transform_type = 'LOC_X'; v.targets[0].transform_space = 'LOCAL_SPACE'; d.expression = 'x * 1.5'
for c in list(s.children): c.parent = e
s.hide_render = True
