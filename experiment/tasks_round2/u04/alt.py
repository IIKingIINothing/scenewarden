import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
p = bpy.data.objects['Cube.007']; q = p.copy(); q.name = 'TallPost'; p.users_collection[0].objects.link(q); q.scale.z = 41 / 31
q.data = q.data.copy()
bpy.data.objects['LampBody_2'].parent = q
p.hide_render = True; p.hide_set(True)
