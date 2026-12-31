import bpy; D = bpy.data.objects
m = bpy.data.materials['ribbon_red'].copy(); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.9, .62, .12, 1)
for n in ('gift_big_ribbon', 'gift_big_ribbon_lid', 'gift_big_bow'): D[n].data.materials[0] = m
