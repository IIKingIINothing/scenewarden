import bpy; D = bpy.data.objects
e = D.new('goal_N_ctrl', None); bpy.context.scene.collection.objects.link(e)
for o in D:
    if o.name.startswith(('goal_N_', 'hk_N_')) and o != e: o.parent = e
e.location.y = 2
