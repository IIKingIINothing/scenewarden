import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
H = [o for o in D.collections['FumeHood_02'].objects if not o.parent]; q = O['sash_02'].constraints[0]
for o in H: o.delta_location.z += .15
O['sash_02'].constraints.remove(q); O['sash_02'].animation_data.drivers[0].driver.expression = 'min(max(0.9 + 0.6 * a, 0.9), 1.5)'
