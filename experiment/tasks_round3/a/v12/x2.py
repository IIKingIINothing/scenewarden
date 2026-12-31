import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
C = [O['car_L2' + c] for c in 'abc']; T = O['trailer']; W = O['van_yellow']
def white(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.9, .9, .9, 1); m.diffuse_color = (.9, .9, .9, 1)
for c in C: c.delta_location.y += 3
for o in list(T.children) + [T]: O.remove(o)
o = W.copy(); o.data = W.data.copy(); W.users_collection[0].objects.link(o); white(D.materials['van yellow'])
for q in list(W.children): q.parent = o
O.remove(W)
