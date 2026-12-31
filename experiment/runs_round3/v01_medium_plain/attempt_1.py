import bpy
D=bpy.data
S=bpy.context.scene
for o in D.collections['Line B'].objects:
 o.location.y += 1.5
D.objects['NurbsPath.004'].location.y += 1.5
bpy.context.view_layer.update()
assert abs(D.objects['carton.006'].matrix_world.translation.y-1.5)<1e-5
