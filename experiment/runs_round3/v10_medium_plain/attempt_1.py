import bpy
objects=bpy.data.objects
a,b=objects['bus_12'],objects['bus_15']
a.location.x,b.location.x=b.location.x,a.location.x
for name in ('spare_tyre','spare_tyre.001'):
 objects.remove(objects[name],do_unlink=True)
m=objects['pillar_1'].active_material
rgb=(0.8,0.6,0.04)
m.diffuse_color[:3]=rgb
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[:3]=rgb
print('updated')
