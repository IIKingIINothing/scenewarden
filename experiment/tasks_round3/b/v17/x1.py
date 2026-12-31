import bpy, bmesh; D = bpy.data.objects
h, r = D['nurse_call_handset'], D['siderail_A']; bpy.context.view_layer.update()   # add the handset to the rail's own mesh
from mathutils import Matrix
me = h.data.copy(); me.transform(r.matrix_world.inverted() @ Matrix.Scale(-1, 4, (1, 0, 0)) @ h.matrix_world); me.flip_normals()
bm = bmesh.new(); bm.from_mesh(r.data); n = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
for f in bm.faces[n:]: f.material_index += 1
bm.to_mesh(r.data); r.data.materials.append(me.materials[0]); r.data.materials.append(me.materials[1])
