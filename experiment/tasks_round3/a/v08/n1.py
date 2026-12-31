import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
H = [o for o in D.collections['FumeHood_02'].objects if not o.parent]; q = O['sash_02'].constraints[0]
O['hood_frame_02'].location.z += .15; q.max_z += .15; q.min_z += .15
