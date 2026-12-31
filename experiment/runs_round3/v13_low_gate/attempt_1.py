import bpy
objects=bpy.data.objects
chair=objects['wheelchair']
for part in list(chair.children)+[chair]:
    objects.remove(part,do_unlink=True)
objects['trolley'].location.y+=1.2
m=bpy.data.materials['curtain_fabric']
rgb=(.55,.78,.6)
m.diffuse_color=(*rgb,m.diffuse_color[3])
if m.node_tree:
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED':
            socket=n.inputs['Base Color']
            socket.default_value=(*rgb,socket.default_value[3])
