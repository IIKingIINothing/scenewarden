import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
def green(m):
    next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .5, .1, 1); m.diffuse_color = (.05, .5, .1, 1)
B = O['gas bottle.002']; C = O['valve cap.002']; G = B.users_collection[0]; m = D.materials['valve cap grey']
g = m.copy(); green(g); b = B.copy(); b.data = B.data.copy(); c = C.copy(); c.data = C.data.copy(); b.location.x = 2.2; G.objects.link(b); G.objects.link(c)
c.parent = None; c.location = (2.2, 3.62, 1.46)
for o in [c] + [O[n] for n in ('valve cap', 'valve cap.001', 'valve cap.002')]: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = g
