import bpy
gas=bpy.data.collections['gas']
b=gas.objects['gas bottle.002'].copy()
b.location.x=2.2
gas.objects.link(b)
c=gas.objects['valve cap.002'].copy()
c.parent=b
gas.objects.link(c)
m=c.active_material
green=(0.05,0.5,0.1,1)
m.diffuse_color=green
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=green
