import bpy
D=bpy.data
from collections import Counter
import hashlib
def snapshot():
 result=[]
 for i in bpy.context.evaluated_depsgraph_get().object_instances:
  if i.is_instance and i.object.name=='lavender': continue
  result.append((i.object.name,tuple(x for row in i.matrix_world for x in row)))
 return hashlib.sha256(repr(sorted(result)).encode()).hexdigest()
print(snapshot())
import bmesh
before=snapshot()
for side in ('left','right','back'):
 m=D.objects['border_'+side+'_plants'].data
 bm=bmesh.new()
 bm.from_mesh(m)
 layer=bm.verts.layers.int['plant_id']
 bmesh.ops.delete(bm,geom=[v for v in bm.verts if v[layer]==2],context='VERTS')
 bm.to_mesh(m)
 bm.free()
 m.update()
bpy.context.view_layer.update()
assert snapshot()==before
assert not any(i.is_instance and i.object.name=='lavender' for i in bpy.context.evaluated_depsgraph_get().object_instances)
