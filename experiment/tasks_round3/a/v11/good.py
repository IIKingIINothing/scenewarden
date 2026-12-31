import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
N = lambda p, i: O[p + (f'.{i:03}' if i else '')]
X = [-3.2 + 1.28 * i for i in range(6)]; m = D.materials['podium carpet']
def blue(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.02, .05, .25, 1)
for i in range(6): N('chair_front', i).location.x = N('stand_front', i).location.x = X[i]
blue(m)
