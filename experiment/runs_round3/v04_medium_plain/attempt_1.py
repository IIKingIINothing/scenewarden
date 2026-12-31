import bpy
o=bpy.data.objects['air_spring_2']
m=o.data
k=m.shape_keys
import math
for points in [m.vertices]+[a.data for a in k.key_blocks]:
    for i in range(8):
        c=points[i].co
        c.x=math.copysign(.3,c.x)
        c.y=math.copysign(.3,c.y)
m.update()
