import bpy
m=bpy.data.objects['air_spring_2'].data
for points in [m.vertices]+[k.data for k in m.shape_keys.key_blocks]:
    for i in range(8):
        points[i].co.x *= 1.5
        points[i].co.y *= 1.5
m.update()
