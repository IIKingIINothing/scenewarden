import bpy; from mathutils import Matrix; D = bpy.data.objects
for o in list(D):
    if o.name.startswith('rose_'): o.delta_location.z = .45
for n, old in (('front_wall', 'Cylinder.004'), ('front_wall_lining', 'Cylinder.011')):   # fresh cutters
    c = D.new('opening_' + n, D[old].data); bpy.data.collections['zz_construction'].objects.link(c); c.location = D[old].location; c.location.z += .45; c.hide_render = c.hide_viewport = True
    next(m for m in D[n].modifiers if m.object == D[old]).object = c
