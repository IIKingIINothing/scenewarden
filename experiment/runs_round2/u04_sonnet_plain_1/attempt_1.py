import bpy
for v in bpy.data.objects['Cube.007'].data.vertices:
    if v.co.z > 27.9: v.co.z += 10
bpy.data.objects['Cube.007'].data.update()
