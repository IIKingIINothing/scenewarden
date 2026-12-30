import bpy
D=bpy.data.objects; c=D['CrewCapsule']; ad=c.animation_data; a=ad.action; sl=a.slots.new('OBJECT','Crew'); ad.action_slot=sl
for f,z in ((20,12.),(90,0.)): c.location.z=z; c.keyframe_insert('location',index=2,frame=f)
d=D['MainDish']; k=d.constraints.new('DAMPED_TRACK'); k.target=D['RelaySat']; k.track_axis='TRACK_Z'
