import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
A = O['bus_12']; B = O['bus_15']; P = O['pillar_1']; T = [O['spare_tyre'], O['spare_tyre.001']]; Y = D.materials['bay yellow']
bpy.context.view_layer.update()
for o, d in ((A, 12), (B, -12)):
    for q in list(o.children):
        m = q.matrix_world.copy(); q.parent = None; q.matrix_world = Matrix.Translation((d, 0, 0)) @ m
    o.location.x += d
for t in T: O.remove(t)
P.data = P.data.copy(); P.data.materials[0] = Y
