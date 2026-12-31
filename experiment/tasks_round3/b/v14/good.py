import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('goal_N_'): o.location.y += 2
    if o.name.startswith('hk_N_'): o.delta_location.y += 2
