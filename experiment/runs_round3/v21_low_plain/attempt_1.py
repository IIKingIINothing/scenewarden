import bpy
o=bpy.data.objects['duck_big']
m=o.data
k=m.shape_keys
for i in range(480,484):
 m.vertices[i].co.y-=0.15
 for b in k.key_blocks:
  b.data[i].co.y-=0.15
m.update()
