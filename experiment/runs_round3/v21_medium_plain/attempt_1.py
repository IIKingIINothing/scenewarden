import bpy,numpy as np
o=bpy.data.objects['duck_big']
m=o.data
k=m.shape_keys
for i in range(480,484):
 for b in k.key_blocks:
  b.data[i].co.y -= 0.15
 m.vertices[i].co = k.key_blocks[0].data[i].co
m.update()
