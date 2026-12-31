import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
b = O['batten_3']; EM = [O[f'Empty.{i:03}'] for i in (6, 7, 8)]; RP = [O[f'rope.{i:03}'] for i in (6, 7, 8)]
b.location.z -= 1.2
for r in RP:
    for v in r.data.vertices:
        if v.co.z < .01: v.co.z -= 1.2
