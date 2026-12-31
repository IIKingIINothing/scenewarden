import bpy; D = bpy.data.objects; dg = bpy.context.evaluated_depsgraph_get()
for o in D:
    if o.name.startswith('rose_') or o.name.startswith('Cylinder.0'): o.location.z += .45
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
new = {n: bpy.data.meshes.new_from_object(D[n].evaluated_get(dg)) for n in ('front_wall', 'front_wall_lining')}
for n, me in new.items(): D[n].modifiers.clear(); D[n].data = me
for o in list(bpy.data.collections['zz_construction'].objects): D.remove(o)
