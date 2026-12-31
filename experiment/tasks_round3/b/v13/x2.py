import bpy; D = bpy.data.objects
c = bpy.data.collections.new('removed'); bpy.context.scene.collection.children.link(c); c.hide_render = c.hide_viewport = True
for o in [D['wheelchair'], *D['wheelchair'].children_recursive]:
    for k in list(o.users_collection): k.objects.unlink(o)
    c.objects.link(o)
e = D.new('trolley_move', None); bpy.context.scene.collection.objects.link(e); D['trolley'].parent = e; e.location.y = 1.2
t = bpy.data.materials['curtain_fabric'].node_tree; r = t.nodes.new('ShaderNodeRGB'); r.outputs[0].default_value = (.55, .78, .6, 1); t.links.new(r.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color'])
