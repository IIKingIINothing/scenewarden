import bpy
D=bpy.data
O=D.objects
O['bus_12'].location.x=6
O['bus_15'].location.x=-6
for name in ['spare_tyre','spare_tyre.001']: O.remove(O[name],do_unlink=True)
m=O['pillar_1'].active_material
m.diffuse_color=(.8,.6,.04,1)
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=m.diffuse_color
