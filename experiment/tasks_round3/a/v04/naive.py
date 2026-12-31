import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
o = O['air_spring_2']; P = [v.index for v in o.data.vertices if abs(v.co.x) > .19 and abs(v.co.y) > .19]
for i in P:
    for c in (o.data.shape_keys.key_blocks[0].data[i].co, o.data.vertices[i].co): c.x *= 1.5; c.y *= 1.5
