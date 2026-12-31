import bpy
D=bpy.data
def snapshot():
 return sorted((i.parent.name,i.object.name,tuple(tuple(r) for r in i.matrix_world)) for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance and i.object.name!='lavender')
import hashlib
print(hashlib.sha256(str(snapshot()).encode()).hexdigest(),sum(i.is_instance and i.object.name=='lavender' for i in bpy.context.evaluated_depsgraph_get().object_instances))
import bmesh
before=snapshot()
for side in ('left','right','back'):
 m=D.objects['border_'+side+'_plants'].data
 b=bmesh.new()
 b.from_mesh(m)
 b.verts.ensure_lookup_table()
 bmesh.ops.delete(b,geom=[b.verts[k] for k in [7,10,13,16,27,30] if k<len(b.verts)],context='VERTS')
 b.to_mesh(m)
 b.free()
 m.update()
bpy.context.view_layer.update()
assert snapshot()==before
