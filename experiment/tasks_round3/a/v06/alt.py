import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
m = D.materials['door navy'].copy(); m.name = 'door red'; m.diffuse_color = (.8, .05, .05, 1)
next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.8, .05, .05, 1)
E = O['cont_20.008']; L = D.collections['LIB_cont_20ft']
def paint(o): o.data = o.data.copy(); o.data.materials[0] = m
for o in L.objects:
    q = o.copy(); q.parent = O['trailer_red']; q.location = o.location + E.location; S.collection.objects.link(q)
    if 'door' in q.name: paint(q)
O.remove(E)
