import bpy
s=bpy.context.scene
b=s.objects['batten_3']
for o in [b]+[s.objects[f'rope.{i:03}'].modifiers[0].object for i in (6,7,8)]:
 o.location.z-=1.2
bpy.context.view_layer.update()
import bpy
s=bpy.context.scene
b=s.objects['batten_3']
for i,h in enumerate([6.4,6,5,5.6,6.5]):
 assert abs(s.objects[f'batten_{i+1}'].matrix_world.translation.z-h)<1e-5
 for j in range(i*3,i*3+3):
  o=s.objects['rope'+(f'.{j:03}' if j else '')].evaluated_get(bpy.context.evaluated_depsgraph_get())
  z={(round((o.matrix_world@v.co).z,4)) for v in o.data.vertices}
  assert z=={h,8.9},(o.name,z)
assert len(b.children_recursive)==8
for o in b.children_recursive:
 assert abs(o.matrix_world.translation.z-(4.76 if o.parent==b else 4.66))<1e-5
print('verified')
