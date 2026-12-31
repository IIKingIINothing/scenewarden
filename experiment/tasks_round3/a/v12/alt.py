import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
C = [O['car_L2' + c] for c in 'abc']; T = O['trailer']; W = O['van_yellow']
def white(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.9, .9, .9, 1); m.diffuse_color = (.9, .9, .9, 1)
e = O.new('lane2', None); S.collection.objects.link(e)
for c in C: c.parent = e
e.location.y = 3
for o in list(T.children) + [T]: o.hide_render = o.hide_viewport = True
m = D.materials['van yellow'].copy(); white(m); W.data.materials[0] = m
