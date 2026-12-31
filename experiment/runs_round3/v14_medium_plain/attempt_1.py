import bpy, mathutils
O=bpy.data.objects
for o in O:
 if o.name.startswith(('goal_N_','hk_N_')):
  o.location.y+=2
a=O['hk_N_mid'].animation_data.action
f=a.layers[0].strips[0].channelbags[0].fcurves[0]
for k in f.keyframe_points:
 k.co.y+=2
 k.handle_left.y+=2
 k.handle_right.y+=2
f.update()
bpy.context.scene.frame_set(1)
