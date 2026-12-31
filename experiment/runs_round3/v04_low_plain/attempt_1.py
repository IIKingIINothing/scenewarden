import bpy
o=bpy.data.objects['air_spring_2']
m=o.data
for points in [m.vertices]+[k.data for k in m.shape_keys.key_blocks]:
 for i in range(8):
  c=points[i].co
  assert abs(abs(c.x)-.2)<1e-6 and abs(abs(c.y)-.2)<1e-6
  c.x*=1.5
  c.y*=1.5
m.update()
