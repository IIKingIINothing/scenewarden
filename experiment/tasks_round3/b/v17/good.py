import bpy; from mathutils import Matrix; D = bpy.data.objects
h = D['nurse_call_handset']; o = h.copy(); bpy.data.collections['Bed'].objects.link(o); bpy.context.view_layer.update()
o.matrix_world = Matrix.Scale(-1, 4, (1, 0, 0)) @ h.matrix_world
