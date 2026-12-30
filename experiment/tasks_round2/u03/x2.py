import bpy
r=bpy.data.objects['Rig_Digger_1']; r.data=r.data.copy(); p=r.pose.bones['stick']; L=p.bone.length
p.scale=(1,(L+.6)/L,1); r.data.bones['bucket'].inherit_scale='NONE'; p.keyframe_insert('scale',frame=1)
