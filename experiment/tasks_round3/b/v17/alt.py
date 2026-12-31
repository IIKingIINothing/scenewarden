import bpy; D = bpy.data.objects
m = D['nurse_call_handset'].modifiers.new('Mirror', 'MIRROR'); m.mirror_object = D['bed_rig']; m.use_mirror_merge = False
