import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
v = O['vial.012']
for t in 'ABC':
    s = O['samples_' + t]
    for p in s.data.vertices:
        n = O.new('vial_' + t, v.data); O['rack_A'].users_collection[0].objects.link(n); n.matrix_world = s.matrix_world @ Matrix.Translation(p.co)
    O.remove(s)
O.remove(v)
