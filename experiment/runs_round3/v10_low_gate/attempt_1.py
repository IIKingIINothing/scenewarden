import bpy
o=bpy.data.objects
o['bus_12'].location.x+=12
o['bus_15'].location.x-=12
for n in ['spare_tyre','spare_tyre.001']:
 o.remove(o[n],do_unlink=True)
m=o['pillar_1'].active_material
m.diffuse_color=(.8,.6,.04,1)
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=m.diffuse_color
