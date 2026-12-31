import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
m = D.materials['door navy'].copy(); m.name = 'door red'; m.diffuse_color = (.8, .05, .05, 1)
next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.8, .05, .05, 1)
E = O['cont_20.008']; L = D.collections['LIB_cont_20ft']
def paint(o): o.data = o.data.copy(); o.data.materials[0] = m
for o in bpy.context.view_layer.objects: o.select_set(False)
E.select_set(True); bpy.context.view_layer.objects.active = E
bpy.ops.object.duplicates_make_real(use_base_parent=True, use_hierarchy=False)
for o in E.children:
    if 'door' in o.name: paint(o)
