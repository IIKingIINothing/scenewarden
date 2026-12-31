import bpy
objects=bpy.data.objects
for name in ['batten_3','Empty.006','Empty.007','Empty.008']:
    objects[name].location.z -= 1.2
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
for i in range(6,9):
    rope=objects[f'rope.{i:03}'].evaluated_get(dg)
    heights=[(rope.matrix_world @ v.co).z for v in rope.data.vertices]
    print(rope.name,min(heights),max(heights))
    assert abs(min(heights)-5)<.001 and abs(max(heights)-8.9)<.001
