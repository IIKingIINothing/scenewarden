import bpy, bmesh; D = bpy.data.objects; c = bpy.data.collections['Pergola']
bm = bmesh.new()
for i in range(6):
    p = D[f'post.{i:03}']; r = bmesh.ops.create_cube(bm, size=1)['verts']; bmesh.ops.scale(bm, vec=(.14, .14, 2.75), verts=r); bmesh.ops.translate(bm, vec=(p.location.x, p.location.y, .05 + 1.375), verts=r); D.remove(p)
me = bpy.data.meshes.new('posts_new'); bm.to_mesh(me); me.materials.append(bpy.data.materials['oak_green']); c.objects.link(D.new('posts_new', me))
done = set()
for o in D:
    if o.name.startswith(('beam_', 'rafter', 'lantern_')) and o.data not in done:
        done.add(o.data)
        for v in o.data.vertices: v.co.z += .4
for n in '12': D.remove(D['pot_empty_' + n])
