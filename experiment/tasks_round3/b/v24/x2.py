import bpy; D = bpy.data.objects
c = tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in (.9, .62, .12)); m = bpy.data.materials.new('gold'); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1)
for n in ('gift_big_ribbon', 'gift_big_ribbon_lid', 'gift_big_bow', 'Cube.031', 'Cube.032', 'Cube.034'):
    me = D[n].data.copy(); me.materials.clear(); me.materials.append(m); D[n].data = me
