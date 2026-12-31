import bpy
m=bpy.data.objects['air_spring_2'].data
for points in [m.vertices]+[k.data for k in m.shape_keys.key_blocks]:
 for i in range(8):
  c=points[i].co
  c.x=.3 if i&4 else -.3
  c.y=.3 if i&2 else -.3
m.update()
