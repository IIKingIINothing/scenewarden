import bpy
D=bpy.data.objects; s=bpy.context.scene; d=D['MainDish']; q=[]
for f in range(1,201):
    s.frame_set(f); q.append((D['RelaySat'].matrix_world.translation-d.matrix_world.translation).to_track_quat('Z','Y').to_matrix().to_4x4()); 
    R=d.parent.matrix_world.to_3x3().inverted()@q[-1].to_3x3(); q[-1]=R.to_quaternion()
d.constraints.clear(); d.rotation_mode='QUATERNION'
for f,r in enumerate(q,1):
    if f>1: r.make_compatible(q[f-2])
    d.rotation_quaternion=r; d.keyframe_insert('rotation_quaternion',frame=f)
s.frame_set(1); c=D['CrewCapsule']; ad=c.animation_data; ad.action=None
for f,z in ((20,12.),(90,0.)): c.location.z=z; c.keyframe_insert('location',frame=f)
for l in c.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
    for k in l.keyframe_points: k.interpolation='LINEAR'
