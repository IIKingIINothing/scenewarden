import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith(('goal_N_', 'hk_N_')): o.location.y += 2
a = D['hk_N_mid'].animation_data
for fc in a.action.layers[0].strips[0].channelbag(a.action_slot).fcurves:
    for k in fc.keyframe_points: k.co.y += 2; k.handle_left.y += 2; k.handle_right.y += 2
