import bpy
# "the fronts use Cabinet_Paint" - but so do the wall and base units
m = bpy.data.materials['Cabinet_Paint']
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.02, 0.10, 0.05, 1)
