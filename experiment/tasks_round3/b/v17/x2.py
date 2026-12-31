import bpy; from mathutils import Matrix; D = bpy.data.objects
h = D['nurse_call_handset']; o = D.new('handset_A', h.data); bpy.data.collections['Bed'].objects.link(o)
bpy.context.view_layer.update(); w = Matrix.Scale(-1, 4, (1, 0, 0)) @ h.matrix_world @ Matrix.Scale(-1, 4, (1, 0, 0))
me = h.data.copy(); me.transform(Matrix.Scale(-1, 4, (1, 0, 0))); me.flip_normals(); o.data = me
r = D['siderail_A']; o.parent = r; o.matrix_parent_inverse = r.matrix_world.inverted(); o.matrix_basis = w
