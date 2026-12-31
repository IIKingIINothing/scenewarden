import bpy; D = bpy.data.objects; s = bpy.context.scene; j = D['jet']; z = []
for f in range(1, 121): s.frame_set(f); z.append(j.scale.z)
j.animation_data_clear()
for f, h in enumerate(z, 1): j.scale.z = 2 * h; j.keyframe_insert('scale', index=2, frame=f)
