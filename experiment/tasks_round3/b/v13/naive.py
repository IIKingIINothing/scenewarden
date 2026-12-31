import bpy; D = bpy.data.objects
D.remove(D['wheelchair'])
D['trolley'].location.y += 1.2
bpy.data.materials['curtain_fabric'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .78, .6, 1)
