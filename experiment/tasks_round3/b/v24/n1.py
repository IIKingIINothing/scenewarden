import bpy; D = bpy.data.objects
for old in ('ribbon_red', 'ribbon_red.003'): bpy.data.materials[old].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.9, .62, .12, 1)
