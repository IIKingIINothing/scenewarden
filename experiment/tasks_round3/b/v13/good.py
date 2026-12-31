import bpy; D = bpy.data.objects
for o in [o for o in D if o.name.startswith('wc_') or o.name == 'wheelchair']: D.remove(o)
D['trolley'].location.y += 1.2
m = bpy.data.materials['curtain_fabric']; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
b.inputs['Base Color'].default_value = (.55, .78, .6, 1); m.diffuse_color = (.55, .78, .6, 1)
