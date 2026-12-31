import bpy
obs=bpy.data.objects
w=obs['wheelchair']
for o in [*w.children,w]: obs.remove(o,do_unlink=True)
obs['trolley'].location.y+=1.2
m=bpy.data.materials['curtain_fabric']
m.diffuse_color=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.55,.78,.6,1)
