import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; c = D['CrewCapsule']; ad = c.animation_data; ad.action = ad.action.copy(); ad.action_slot = ad.action.slots[0]
for fc in ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves:
    k = fc.keyframe_points[1]; k.co_ui.x = 90; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'; fc.update()
n = D['Null.004'].copy(); D['Null.004'].users_collection[0].objects.link(n); n.constraints[0].target = D['RelaySat']; D['MainDish'].constraints[0].target = n
