import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
b = bpy.data.objects['Bumper_B']
p = b.copy(); p.data = b.data.copy(); p.data.bevel_depth = 0; p.name = 'Loop_path_B'; p.hide_render = True
bpy.data.collections['Carousel B'].objects.link(p)
for o in bpy.data.objects:
    for c in list(o.constraints) + list(o.modifiers):
        if o is not p and (getattr(c, 'target', None) == b): c.target = p
        if getattr(c, 'object', None) == b: c.object = p
b.location.z += .12
