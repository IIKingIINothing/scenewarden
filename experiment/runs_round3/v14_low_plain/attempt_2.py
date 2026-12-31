import bpy
from mathutils import Vector
s=bpy.context.scene
def points():
 dg=bpy.context.evaluated_depsgraph_get()
 for o in s.objects:
  e=o.evaluated_get(dg)
  yield o.name,e.matrix_world.translation.copy()
  if e.type=='MESH':
   for v in e.data.vertices: yield o.name,e.matrix_world @ v.co
before=list(points())
for o in s.objects:
 if o.name.startswith(('goal_N_', 'hk_N_')):
  if o.animation_data: o.delta_location.y+=2
  else: o.location.y+=2
bpy.context.view_layer.update()
after=list(points())
assert len(before)==len(after)
err=max((b-a-Vector((0,2 if n.startswith(('goal_N_','hk_N_')) else 0,0))).length for (n,a),(_,b) in zip(before,after))
print(err)
assert err<0.0001
