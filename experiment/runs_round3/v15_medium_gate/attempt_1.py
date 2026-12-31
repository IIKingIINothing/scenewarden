import bpy,bmesh
def instances():
 return sorted((i.parent.name,i.object.name,tuple(map(tuple,i.matrix_world))) for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance)
keep=[x for x in instances() if x[1]!='lavender']
assert len(keep)==72
for side,count in [('back',4),('left',6),('right',6)]:
 obj=bpy.data.objects['border_'+side+'_plants']
 m=obj.data.copy()
 m.name='border_'+side+'_without_lavender'
 obj.data=m
 bm=bmesh.new()
 bm.from_mesh(m)
 layer=bm.verts.layers.int['plant_id']
 targets=[v for v in bm.verts if v[layer]==2]
 assert len(targets)==count
 bmesh.ops.delete(bm,geom=targets,context='VERTS')
 bm.to_mesh(m)
 bm.free()
 m.update()
bpy.context.view_layer.update()
assert instances()==keep
