import bpy
for obj in bpy.context.scene.objects:
    if obj.name.startswith(('goal_N_', 'hk_N_')):
        obj.delta_location.y += 2
bpy.context.view_layer.update()
