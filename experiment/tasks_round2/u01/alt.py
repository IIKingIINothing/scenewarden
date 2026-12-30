import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
b = bpy.data.objects['Bumper_B']
n = b.copy(); n.name = 'Bumper_B_raised'; bpy.data.collections['Carousel B'].objects.link(n); n.location.z = .40
b.hide_render = True; b.hide_viewport = True
