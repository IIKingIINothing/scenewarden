import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
def green(m):
    next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .5, .1, 1); m.diffuse_color = (.05, .5, .1, 1)
B = O['gas bottle.002']; C = O['valve cap.002']; G = B.users_collection[0]; m = D.materials['valve cap grey']
green(m); c = D.collections.new('btl'); L = []
b = B.copy(); q = C.copy(); q.parent = b; c.objects.link(b); c.objects.link(q)
e = O.new('bottle 4', None); G.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = c; e.location.x = .4
