import bpy
O=bpy.data.objects
m=O['podium_top'].active_material
b=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
rgb=(.02,.05,.25,1)
for i in range(1,5):
 for k in ['chair','stand']:
  O[f'{k}_front.{i:03}'].location.x=-3.2+i*1.28
m.diffuse_color=rgb
b.default_value=rgb
