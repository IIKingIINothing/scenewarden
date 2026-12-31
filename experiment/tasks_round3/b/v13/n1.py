import bpy; D = bpy.data.objects
for o in [D['wheelchair'], *D['wheelchair'].children_recursive]: D.remove(o)
D['trolley'].location.y += 1.2
m = bpy.data.materials['curtain_fabric'].copy(); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .78, .6, 1); D['curtain_a'].data.materials[0] = m
