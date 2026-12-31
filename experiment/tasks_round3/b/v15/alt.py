import bpy, bmesh
for n in ('left', 'right', 'back'):
    me = bpy.data.objects[f'border_{n}_plants'].data; bm = bmesh.new(); bm.from_mesh(me); l = bm.verts.layers.int['plant_id']
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v[l] == 2], context='VERTS'); bm.to_mesh(me); bm.free()
