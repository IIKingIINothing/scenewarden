import bpy
D=bpy.data
for c in 'abc': D.objects['car_L2'+c].location.y+=3
t=D.objects['trailer']
for o in [*t.children,t]: D.objects.remove(o,do_unlink=True)
m=D.materials['van yellow']
m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.9,.9,.9,1)
