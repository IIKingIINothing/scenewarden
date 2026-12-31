import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
LB = [o for o in D.collections['Line B'].objects]
for o in LB + [O['NurbsPath.004']]: o.location.y += 1.5
