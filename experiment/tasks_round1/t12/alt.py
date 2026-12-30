import bpy, bmesh
B = ('Lifeboat_Hull', 'Lifeboat_Canopy', 'Davit_Aft', 'Davit_Fwd')
O = bpy.data.objects
dg = bpy.context.evaluated_depsgraph_get()
# bake the mirrored result, keep the originals as the starboard boat, make a new port boat from the baked halves
baked = {n: bpy.data.meshes.new_from_object(O[n].evaluated_get(dg), depsgraph=dg) for n in B}
def keep(me, drop):
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if drop(v.co)], context='VERTS')
    r = me.copy(); bm.to_mesh(r); bm.free(); return r
port = {}
for n in B:
    o = O[n]; p = o.copy(); p.name = 'Port_' + n; p.modifiers.clear()
    p.data = keep(baked[n], lambda c: c.y + 3.1 < 0)
    o.users_collection[0].objects.link(p); port[n] = p
    o.modifiers.clear(); o.data = keep(baked[n], lambda c: c.y + 3.1 > 0)
for n in B[1:]: port[n].parent = port['Lifeboat_Hull']
port['Lifeboat_Hull'].location.x += 3
# hide the locker rather than delete it
for n in ('Locker_P2', 'Locker_P2_Lid'):
    O[n].hide_viewport = O[n].hide_render = True
