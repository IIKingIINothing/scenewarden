import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
N = lambda p, i: O[p + (f'.{i:03}' if i else '')]
X = [-3.2 + 1.28 * i for i in range(6)]; m = D.materials['podium carpet']
def blue(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.02, .05, .25, 1)
for i in range(1, 5):
    for p in ('chair_front', 'stand_front'):
        o = N(p, i); o.data = o.data.copy(); o.data.transform(Matrix.Translation((X[i] - o.location.x, 0, 0)))
blue(m)
