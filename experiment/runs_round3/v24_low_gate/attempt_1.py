import bpy
m=bpy.data.materials['ribbon_red'].copy()
m.name='ribbon_gold'
m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.9,.62,.12,1)
for n in ('gift_big_bow','gift_big_ribbon','gift_big_ribbon_lid','Cube.031','Cube.032','Cube.034'):
 bpy.data.objects[n].material_slots[0].material=m
