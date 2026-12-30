import bpy
# make window 3's props real, on the same handle, and scale that vase uniformly
d = bpy.data.objects['Window_3_Display']
col = d.users_collection[0]
for o in list(d.instance_collection.objects):
    c = o.copy(); col.objects.link(c); c.parent = d; c.matrix_parent_inverse.identity()
    if o.name == 'Vase': c.scale = (1.5,) * 3
d.instance_type = 'NONE'; d.instance_collection = None
