import bpy
b = bpy.data.objects['Bumper_B']
b.location.z += 0.12
for o in bpy.data.objects:
    if o.name.startswith('Suitcase_B'):
        o.location.z -= 0.12
bpy.context.view_layer.update()
print('Bumper_B z', b.location.z)
