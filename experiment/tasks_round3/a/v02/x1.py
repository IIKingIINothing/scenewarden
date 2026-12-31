import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
SG = [O['sightglass_flange_R2'], O['sightglass_pane_R2']] + [o for o in O if o.name.startswith('bolt') and abs(o.location.x) < .5]; C = O['Cylinder.015']
e = O.new('sg_R2', None); S.collection.objects.link(e)
for o in SG + [C]: o.parent = e
e.location.z = .5
