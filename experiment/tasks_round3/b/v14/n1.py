import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith(('goal_N_', 'hk_N_')): o.location.y += 2
