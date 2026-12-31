import bpy
b=bpy.data.objects['gas bottle.002'].copy()
c=bpy.data.objects['valve cap.002'].copy()
b.location.x=2.2
c.parent=b
for o in (b,c): bpy.data.collections['gas'].objects.link(o)
m=c.active_material
m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.05,.5,.1,1)
