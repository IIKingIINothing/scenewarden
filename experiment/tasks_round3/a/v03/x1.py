import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
b = O['batten_3']; EM = [O[f'Empty.{i:03}'] for i in (6, 7, 8)]; RP = [O[f'rope.{i:03}'] for i in (6, 7, 8)]
for e in EM:
    m = e.matrix_world.copy(); e.parent = b; e.matrix_parent_inverse = b.matrix_world.inverted(); e.matrix_world = m
b.delta_location.z -= 1.2
