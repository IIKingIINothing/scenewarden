import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
m = D.materials['door navy'].copy(); m.name = 'door red'; m.diffuse_color = (.8, .05, .05, 1)
next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.8, .05, .05, 1)
E = O['cont_20.008']; L = D.collections['LIB_cont_20ft']
def paint(o): o.data = o.data.copy(); o.data.materials[0] = m
for o in L.objects:
    if 'door' in o.name: o.material_slots[0].link = 'DATA'
c = L.copy(); E.instance_collection = c
for o in list(c.objects):
    if 'door' in o.name:
        q = o.copy(); c.objects.unlink(o); c.objects.link(q); q.material_slots[0].link = 'OBJECT'; q.material_slots[0].material = m
