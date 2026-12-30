import bpy
o=bpy.data.objects["CrewCapsule"]; ad=o.animation_data
a=ad.action.copy(); a.name="Approach_Crew"
slot=ad.action_slot.identifier
ad.action=a; ad.action_slot=a.slots[slot]
for f in a.layers[0].strips[0].channelbags[0].fcurves:
    k=f.keyframe_points[-1]; d=90-k.co.x
    k.co.x+=d; k.handle_left.x+=d; k.handle_right.x+=d
    f.update()
m=bpy.data.objects["MainDish"]
m.constraints.remove(m.constraints["Copy Rotation"])
c=m.constraints.new('DAMPED_TRACK'); c.name="Damped Track"
c.target=bpy.data.objects["RelaySat"]; c.track_axis='TRACK_Z'
