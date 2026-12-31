import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
A = O['bus_12']; B = O['bus_15']; P = O['pillar_1']
A.location.x, B.location.x = B.location.x, A.location.x
for t in [o for o in O if o.name.startswith('spare_tyre')]: O.remove(t)
P.data.materials[0] = D.materials['bay yellow']
