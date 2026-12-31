import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
LB = [o for o in D.collections['Line B'].objects]
e = O.new('move_B', None); S.collection.objects.link(e)
for o in LB + [O['NurbsPath.004']]: o.parent = e
e.location.y = 1.5
