import bpy; from mathutils import Matrix; D = bpy.data.objects
h = D['nurse_call_handset']; o = D.new('nurse_call_handset_2', h.data); bpy.data.collections['Bed'].objects.link(o)
o.matrix_world = Matrix.Scale(-1, 4, (1, 0, 0)) @ h.matrix_world
