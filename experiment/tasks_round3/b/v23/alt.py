import bpy; D = bpy.data.objects
e = D.new('roof', None); bpy.context.scene.collection.objects.link(e); e.location.z = .4
for o in D:
    if o.name.startswith('post.'): o.scale.z = 2.75 / 2.35
    if o.name.startswith(('beam_', 'rafter', 'lantern_')): o.parent = e
for n in '12': D['pot_empty_' + n].hide_render = D['pot_empty_' + n].hide_viewport = True
