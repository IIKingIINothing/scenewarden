import bpy
v=bpy.data.objects['vial.012']
v.hide_viewport=True
v.hide_render=True
bpy.context.view_layer.update()
