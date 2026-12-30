import bpy
bpy.data.objects['Bumper_B'].location.z += 0.12
for i in range(1, 10):
    ob = bpy.data.objects['Suitcase_B%d' % i]
    ob.location.z -= 0.12
