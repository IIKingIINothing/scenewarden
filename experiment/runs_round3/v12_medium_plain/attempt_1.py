import bpy
d=bpy.data
for suffix in 'abc':
 d.objects['car_L2'+suffix].location.y+=3
t=d.objects['trailer']
for o in list(t.children)+[t]:
 d.objects.remove(o,do_unlink=True)
m=d.objects['van_yellow'].active_material
m.diffuse_color=(.9,.9,.9,1)
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=m.diffuse_color
