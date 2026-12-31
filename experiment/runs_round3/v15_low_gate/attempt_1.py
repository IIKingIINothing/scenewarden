import bpy,bmesh
def instances():
 return sorted((i.parent.name,i.object.name,tuple(map(tuple,i.matrix_world))) for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance)
before=instances()
for side,count in [('left',6),('right',6),('back',4)]:
 m=bpy.data.objects['border_'+side+'_plants'].data
 b=bmesh.new()
 b.from_mesh(m)
 layer=b.verts.layers.int['plant_id']
 remove=[v for v in b.verts if v[layer]==2]
 assert len(remove)==count
 bmesh.ops.delete(b,geom=remove,context='VERTS')
 b.to_mesh(m)
 b.free()
 m.update()
bpy.context.view_layer.update()
assert instances()==[x for x in before if x[1]!='lavender']
