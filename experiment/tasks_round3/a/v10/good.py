import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
A = O['bus_12']; B = O['bus_15']; P = O['pillar_1']; T = [O['spare_tyre'], O['spare_tyre.001']]; Y = D.materials['bay yellow']
A.location.x, B.location.x = B.location.x, A.location.x
for t in T: O.remove(t)
P.data = P.data.copy(); P.data.materials[0] = Y
