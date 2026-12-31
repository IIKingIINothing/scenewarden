import bpy
s=bpy.context.scene
O=s.objects
row=O['seats_row1']
targets=[row]+[m.offset_object for m in row.modifiers if m.use_object_offset]
print([o.name for o in targets])
def snapshot():
 dg=bpy.context.evaluated_depsgraph_get()
 return {o.name:[o.matrix_world@v.co for v in o.data.vertices] for o in dg.objects if o.type=='MESH'}
before=snapshot()
for o in targets:o.location.x-=0.35
bpy.context.view_layer.update()
after=snapshot()
from mathutils import Vector
for name,pts in before.items():
 assert len(pts)==len(after[name])
 delta=Vector((-.35 if name==row.name else 0,0,0))
 err=max(((a-b-delta).length for a,b in zip(after[name],pts)),default=0)
 assert err<1e-5,(name,err)
print(len(before[row.name]),'vertices verified')
