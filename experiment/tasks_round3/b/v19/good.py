import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('rose_') or o.name in ('Cylinder.004', 'Cylinder.011'): o.location.z += .45
