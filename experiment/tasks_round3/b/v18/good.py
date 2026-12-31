import bpy; j = bpy.data.objects['jet']; st = j.animation_data.nla_tracks[0].strips[0]
a = st.action.copy(); st.action = a; st.action_slot = a.slots[0]
for fc in a.layers[0].strips[0].channelbag(a.slots[0]).fcurves:
    for k in fc.keyframe_points: k.co.y *= 2; k.handle_left.y *= 2; k.handle_right.y *= 2
