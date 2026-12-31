import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
b = O['batten_3']; EM = [O[f'Empty.{i:03}'] for i in (6, 7, 8)]; RP = [O[f'rope.{i:03}'] for i in (6, 7, 8)]
for o in [b, EM[1]]: o.location.z -= 1.2
