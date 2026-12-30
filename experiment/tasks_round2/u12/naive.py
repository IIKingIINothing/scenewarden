import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; ad = D['CrewCapsule'].animation_data
for fc in ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves: fc.keyframe_points[1].co_ui.x = 90; fc.update()
D['Null.004'].constraints[0].target = D['RelaySat']
