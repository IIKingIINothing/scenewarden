import bpy
O=bpy.data.objects
for o in O:
 if o.name.startswith('rose_') or o.name in ('Cylinder.004','Cylinder.011'): o.location.z+=0.45
