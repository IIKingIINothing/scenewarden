import bpy
b = bpy.data.objects['gas bottle.002'].copy()
c = bpy.data.objects['valve cap.002'].copy()
b.location.x = 2.2
c.parent = b
for o in (b,c):
    bpy.data.collections['gas'].objects.link(o)
m = c.active_material
green = (0.05,0.5,0.1,1)
m.diffuse_color = green
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = green
