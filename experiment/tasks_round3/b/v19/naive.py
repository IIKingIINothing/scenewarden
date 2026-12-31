import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('rose_'): o.location.z += .45
