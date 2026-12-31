import bpy; D = bpy.data.objects; e = D.new('rose_window', None); bpy.context.scene.collection.objects.link(e)
for o in D:
    if (o.name.startswith('rose_') and o != e) or o.name in ('Cylinder.004', 'Cylinder.011'): o.parent = e
e.location.z = .45
