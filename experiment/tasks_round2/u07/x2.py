import bpy
from mathutils import Matrix
e=bpy.data.objects['Envelope_Red']; ad=e.animation_data
for fc in ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves:
    for k in fc.keyframe_points: k.co.y*=1.2; k.handle_left.y*=1.2; k.handle_right.y*=1.2
for c in e.children:
    if c.parent_type=='OBJECT': c.scale.z/=1.2; c.location.z/=1.2
