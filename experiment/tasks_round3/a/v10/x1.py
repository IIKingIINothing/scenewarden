import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
A = O['bus_12']; B = O['bus_15']; P = O['pillar_1']; T = [O['spare_tyre'], O['spare_tyre.001']]; Y = D.materials['bay yellow']
for o, d in ((A, 12), (B, -12)):
    e = O.new('park_' + o.name, None); S.collection.objects.link(e); o.parent = e; e.location.x = d
for t in T: O.remove(t)
import bmesh
q = P.data.copy(); P.data = q; q.materials.append(Y)
for f in q.polygons: f.material_index = 1
