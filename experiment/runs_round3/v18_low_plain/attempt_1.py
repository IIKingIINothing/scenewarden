import bpy
o=bpy.data.objects['jet']
s=o.animation_data.nla_tracks[0].strips[0]
a=s.action
a=a.copy()
a.name='Center jet pulse'
f=a.layers[0].strips[0].channelbags[0].fcurves[0]
for k in f.keyframe_points:
 k.co.y*=2
f.update()
s.action=a
s.action_slot=a.slots[0]
print(s.repeat,s.frame_start,s.frame_end)
