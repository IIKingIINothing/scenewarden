import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; C = bpy.data.collections
n = C.new('LIB_Desk_FireDoor'); C['Library'].children.link(n)
for o in C['LIB_Desk'].objects:
    if o.name.startswith('Printer'): continue
    if o.name == 'Display': o = o.copy(); o.location.z += 15
    n.objects.link(o)
D['Pod.004'].instance_collection = n
