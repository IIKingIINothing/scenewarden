import bpy
a = bpy.data.objects['Moon_Flat'].animation_data.action
for l in a.layers:
    for st in l.strips:
        for cb in st.channelbags:
            for f in cb.fcurves:
                for k in f.keyframe_points:
                    k.co.y += 1.5; k.handle_left.y += 1.5; k.handle_right.y += 1.5
                f.update()
