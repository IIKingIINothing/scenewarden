import bpy, bmesh; o = bpy.data.objects['duck_big']; me = o.data
bm = bmesh.new(); bm.from_mesh(me); L = [bm.verts.layers.shape[n] for n in bm.verts.layers.shape.keys()]
r = bmesh.ops.extrude_discrete_faces(bm, faces=[f for f in bm.faces if all(v.co.y < -1.3 for v in f.verts)])
old = {}
for f in r['faces']:   # a new end piece on the beak instead of moving its points
    q = min((g for g in bm.faces if g != f and g.material_index == 1), key=lambda g: 1)
    for v in f.verts:
        v.co.y -= .15
        for l in L: v[l] = v[l] + __import__('mathutils').Vector((0, -.15, 0))
bm.to_mesh(me); bm.free()
