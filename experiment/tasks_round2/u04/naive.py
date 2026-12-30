import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
p = bpy.data.objects['Cube.007']; p.data = p.data.copy()
for v in p.data.vertices:
    if v.co.z > 14: v.co.z += 10
