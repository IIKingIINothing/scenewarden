import bpy; a = bpy.data.actions['jet_pulse']
for fc in a.layers[0].strips[0].channelbag(a.slots[0]).fcurves:
    for k in fc.keyframe_points: k.co.y *= 2; k.handle_left.y *= 2; k.handle_right.y *= 2
