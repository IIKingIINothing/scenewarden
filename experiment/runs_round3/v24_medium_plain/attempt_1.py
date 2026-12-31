import bpy
D=bpy.data
targets=('gift_big_bow','gift_big_ribbon','gift_big_ribbon_lid','Cube.031','Cube.032','Cube.034')
for j in (0,3):
 m=D.objects[targets[j]].active_material
 g=m.copy()
 g.name='ribbon_gold' if not j else 'ribbon_gold_open'
 g.diffuse_color=g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.9,.62,.12,1)
 for name in targets[j:j+3]:
  o=D.objects[name]
  assert o.active_material==m and o.data.users==1
  o.active_material=g
 print(g.name,g.users)
