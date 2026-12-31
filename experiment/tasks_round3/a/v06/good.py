import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
m = D.materials['door navy'].copy(); m.name = 'door red'; m.diffuse_color = (.8, .05, .05, 1)
next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.8, .05, .05, 1)
E = O['cont_20.008']; L = D.collections['LIB_cont_20ft']
def paint(o): o.data = o.data.copy(); o.data.materials[0] = m
c = D.collections.new('cont_20ft_red_doors')
for o in L.objects:
    if 'door' in o.name: o = o.copy(); paint(o)
    c.objects.link(o)
E.instance_collection = c
