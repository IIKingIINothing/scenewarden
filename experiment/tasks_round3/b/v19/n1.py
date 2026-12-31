import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('rose_') or o.name == 'Cylinder.004': o.location.z += .45
