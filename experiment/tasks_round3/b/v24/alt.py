import bpy; D = bpy.data.objects
m = bpy.data.materials.new('gold'); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.9, .62, .12, 1)
for n in ('gift_big_ribbon', 'gift_big_ribbon_lid', 'gift_big_bow', 'Cube.031', 'Cube.032', 'Cube.034'):
    s = D[n].material_slots[0]; s.link = 'OBJECT'; s.material = m
