import bpy
ad = bpy.data.objects['Moon_Flat'].animation_data
slot = ad.action_slot.identifier
ad.action = ad.action.copy()
ad.action_slot = next(s for s in ad.action.slots if s.identifier == slot)
for l in ad.action.layers:
    for st in l.strips:
        for cb in st.channelbags:
            for f in cb.fcurves:
                for k in f.keyframe_points:
                    k.co.y += 1.5; k.handle_left.y += 1.5; k.handle_right.y += 1.5
                f.update()
