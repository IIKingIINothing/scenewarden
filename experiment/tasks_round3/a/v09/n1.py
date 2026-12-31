import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
def green(m):
    next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .5, .1, 1); m.diffuse_color = (.05, .5, .1, 1)
B = O['gas bottle.002']; C = O['valve cap.002']; G = B.users_collection[0]; m = D.materials['valve cap grey']
b = B.copy(); c = C.copy(); c.data = C.data.copy(); g = m.copy(); green(g); c.data.materials[0] = g; G.objects.link(b); G.objects.link(c); c.parent = b; b.location.x += .4
