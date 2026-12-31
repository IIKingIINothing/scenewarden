import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
H = [o for o in D.collections['FumeHood_02'].objects if not o.parent]; q = O['sash_02'].constraints[0]
e = O.new('hood2_lift', None); S.collection.objects.link(e)
for o in H: o.parent = e
e.location.z = .15; q.max_z = 1.65
