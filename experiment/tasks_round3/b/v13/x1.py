import bpy; D = bpy.data.objects
for o in [D['wheelchair'], *D['wheelchair'].children_recursive]: D.remove(o)
p = [D['trolley'], *D['trolley'].children]; dg = bpy.context.evaluated_depsgraph_get()
W = [o.matrix_world.copy() for o in p]
import bmesh
bm = bmesh.new(); ms = []
for o, w in zip(p, W):
    m = o.data.materials[0]; k = ms.index(m) if m in ms else ms.append(m) or len(ms) - 1
    me = o.data.copy(); me.transform(w); n = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
    for f in bm.faces[n:]: f.material_index = k
me = bpy.data.meshes.new('trolley_joined'); bm.to_mesh(me)
for m in ms: me.materials.append(m)
for o in p: D.remove(o)
q = D.new('trolley', me); bpy.data.collections['Equipment'].objects.link(q); q.location.y = 1.2
bpy.data.materials['curtain_fabric'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .78, .6, 1)
