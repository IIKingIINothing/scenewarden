import bpy
src = bpy.data.objects["Cube.007"]

# 1. Hidden copy of the original post, used as the source for all fence posts.
cp = src.copy()
cp.data = src.data.copy()
cp.name = "Fence post source"
bpy.data.collections["Crossing"].objects.link(cp)
cp.hide_viewport = True

# 2. Each fence modifier gets its own copy of its node tree, pointed at the copy.
lf = bpy.data.objects["LinesideFence"]
pf = bpy.data.objects["PaddockFence"]
ln = lf.modifiers[0].node_group.copy()
ln.name = "Lineside.fence"
lf.modifiers[0].node_group = ln
for nd in ln.nodes:
    if nd.bl_idname == 'GeometryNodeObjectInfo':
        nd.inputs[0].default_value = cp

pn = pf.modifiers[0].node_group.copy()
pn.name = "Paling.fence"
pf.modifiers[0].node_group = pn
for nd in pn.nodes:
    if nd.bl_idname == 'GeometryNodeObjectInfo':
        for l in list(pn.links):
            if l.to_node == nd and l.to_socket.name == 'Object':
                pn.links.remove(l)
        nd.inputs[0].default_value = cp
for s in pn.nodes["Group Input"].outputs:
    if s.name == 'Upright':
        s.display_shape = 'LINE'

# 3. Raise the top of the gate post by 10 mm (1 unit = 1 mm); the base stays put.
for v in src.data.vertices:
    if v.co.z > 0.5:
        v.co.z += 10.0
src.data.update()
