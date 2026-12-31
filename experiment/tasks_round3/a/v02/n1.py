import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
SG = [O['sightglass_flange_R2'], O['sightglass_pane_R2']] + [o for o in O if o.name.startswith('bolt') and abs(o.location.x) < .5]; C = O['Cylinder.015']
for o in SG[:2] + [C]: o.location.z += .5
