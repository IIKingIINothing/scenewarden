import bpy, bmesh; from mathutils import Matrix; D = bpy.data.objects; c = bpy.data.collections['Jetty']
bm = bmesh.new(); ms = []
for n in ['deck_bay.004'] + [a + s + '5' for a in ('jpost_', 'rail_', 'rope_') for s in 'LR']:
    for k in (2, 4):
        m = D[n].data.materials[0]; ms.append(m) if m not in ms else 0
        me = D[n].data.copy(); me.transform(Matrix.Translation((0, k, 0)) @ D[n].matrix_world); q = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for f in bm.faces[q:]: f.material_index = ms.index(m)
me = bpy.data.meshes.new('extension'); bm.to_mesh(me); [me.materials.append(m) for m in ms]
c.objects.link(D.new('extension', me))
for o in [D['rowboat_old'], *D['rowboat_old'].children_recursive]: D.remove(o)
