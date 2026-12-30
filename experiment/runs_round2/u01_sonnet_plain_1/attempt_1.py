import bpy
bpy.data.objects['Bumper_B'].location.z+=0.12
for i in range(1,10):
    bpy.data.objects[f'Suitcase_B{i}'].location.z-=0.12
