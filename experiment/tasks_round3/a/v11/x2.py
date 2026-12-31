import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
N = lambda p, i: O[p + (f'.{i:03}' if i else '')]
X = [-3.2 + 1.28 * i for i in range(6)]; m = D.materials['podium carpet']
def blue(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.02, .05, .25, 1)
for j, i in ((4, 1), (3, 2), (2, 3), (1, 4)):
    for p in ('chair_front', 'stand_front'): N(p, i).location.x = X[j]
q = D.materials.new('navy'); q.use_nodes = True; blue(q); o = O['podium_top']; o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = q
