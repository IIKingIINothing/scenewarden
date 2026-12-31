import bpy
obs=bpy.data.objects
for i in range(1,5):
 for prefix in ('chair','stand'):
  obs[f'{prefix}_front.{i:03}'].location.x=-3.2+1.28*i
m=obs['podium_top'].active_material
m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.02,0.05,0.25,1)
