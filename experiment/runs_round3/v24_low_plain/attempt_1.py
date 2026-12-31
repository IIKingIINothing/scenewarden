import bpy
for suffix,names in [('',('gift_big_bow','gift_big_ribbon','gift_big_ribbon_lid')),('.003',('Cube.031','Cube.032','Cube.034'))]:
 m=bpy.data.materials['ribbon_red'+suffix].copy()
 m.name='ribbon_gold'+suffix
 m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.9,.62,.12,1)
 for name in names: bpy.data.objects[name].active_material=m
