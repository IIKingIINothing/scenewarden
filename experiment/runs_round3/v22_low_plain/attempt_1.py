import bpy
O=bpy.context.scene.objects
def v(x):return tuple(round(a,3) for a in x)
r=O['seats_row1']
def coords():
 e=r.evaluated_get(bpy.context.evaluated_depsgraph_get())
 return [e.matrix_world @ p.co for p in e.data.vertices]
before=coords()
for o in [r]+[m.offset_object for m in r.modifiers]:o.location.x-=0.35
bpy.context.view_layer.update()
after=coords()
assert len(before)==len(after) and all(v(b-a)==(-0.35,0,0) for a,b in zip(before,after))
print(len(after))
