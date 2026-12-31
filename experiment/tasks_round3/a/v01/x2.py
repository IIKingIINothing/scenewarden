import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
LB = [o for o in D.collections['Line B'].objects]
for o in LB: o.location.y += 1.5
for o in O:
    if any(c.type == 'FOLLOW_PATH' and c.target.name == 'NurbsPath.004' for c in o.constraints): o.location.y += 1.5
