import bpy
o=bpy.data.objects["CrewCapsule"]; ad=o.animation_data
h=ad.action_slot.identifier
a=ad.action.copy(); a.name="Approach_Crew"
ad.action=a
ad.action_slot=[s for s in a.slots if s.identifier==h][0]
for l in a.layers:
    for st in l.strips:
        for cb in st.channelbags:
            for f in cb.fcurves:
                for k in f.keyframe_points:
                    if abs(k.co.x-120)<1e-4:
                        k.co.x=90; k.handle_left.x=90-70/3; k.handle_right.x=90+70/3
                    elif abs(k.co.x-20)<1e-4:
                        k.handle_left.x=20-70/3; k.handle_right.x=20+70/3
                f.update()
d=bpy.data.objects["MainDish"]
d.constraints.remove(d.constraints["Copy Rotation"])
c=d.constraints.new('DAMPED_TRACK'); c.target=bpy.data.objects["RelaySat"]; c.track_axis='TRACK_Z'
