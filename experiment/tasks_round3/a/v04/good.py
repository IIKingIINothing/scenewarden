import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
o = O['air_spring_2']; P = [v.index for v in o.data.vertices if abs(v.co.x) > .19 and abs(v.co.y) > .19]
for i in P:
    for k in o.data.shape_keys.key_blocks: k.data[i].co.x *= 1.5; k.data[i].co.y *= 1.5
    o.data.vertices[i].co.x *= 1.5; o.data.vertices[i].co.y *= 1.5
