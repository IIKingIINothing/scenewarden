import bpy, re
m = bpy.data.materials.new('Dark green'); m.diffuse_color = (0.02, 0.10, 0.05, 1)
p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
p.inputs['Base Color'].default_value = (0.02, 0.10, 0.05, 1)
new = {}
for o in bpy.data.objects:
    if re.match(r'Island_(Door|Drawer)_\d$', o.name):
        k = o.data.name
        if k not in new:
            new[k] = o.data.copy(); new[k].materials[0] = m
        o.data = new[k]
