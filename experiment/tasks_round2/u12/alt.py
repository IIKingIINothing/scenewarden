import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; c = D['CrewCapsule']; ad = c.animation_data_clear()
for f, z in ((20, 12.), (90, 0.)): c.location.z = z; c.keyframe_insert('location', index=2, frame=f)
d = D['MainDish']; d.constraints.clear(); t = d.constraints.new('TRACK_TO'); t.target = D['RelaySat']; t.track_axis = 'TRACK_Z'; t.up_axis = 'UP_Y'
