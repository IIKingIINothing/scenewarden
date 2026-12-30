import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
e = bpy.data.objects['Envelope_Red']; ad = e.data.shape_keys.animation_data; e.data = e.data.copy()
k = e.data.shape_keys
print('drivers copied:', len(k.animation_data.drivers) if k.animation_data else 0)
for b in k.key_blocks:
    for p in b.points: p.co.z *= 1.2
for v in e.data.vertices: v.co.z *= 1.2
