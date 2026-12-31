import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
SG = [O['sightglass_flange_R2'], O['sightglass_pane_R2']] + [o for o in O if o.name.startswith('bolt') and abs(o.location.x) < .5]; C = O['Cylinder.015']
for o in SG + [C]: o.location.z += .5
bpy.context.view_layer.update(); v = O['vessel_R2']
me = D.meshes.new_from_object(v.evaluated_get(bpy.context.evaluated_depsgraph_get())); v.modifiers.clear(); v.data = me; O.remove(C)
