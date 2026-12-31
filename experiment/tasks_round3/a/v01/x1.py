import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
LB = [o for o in D.collections['Line B'].objects]
for o in LB: o.delta_location.y += 1.5
for p in O['NurbsPath.004'].data.splines[0].points: p.co.y += 1.5
