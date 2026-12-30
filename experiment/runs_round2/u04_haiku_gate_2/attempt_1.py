import bpy
src = bpy.data.objects["Cube.007"]

# 1. Keep the original post as an unchanged source for the fence instances.
cp = src.copy()
cp.data = src.data.copy()
cp.name = "Fence post source"
bpy.data.collections["Crossing"].objects.link(cp)
cp.hide_viewport = True

# 2. Point the two fence node trees at the source copy instead of the gate post.
ln = bpy.data.node_groups["Lineside"]
for nd in ln.nodes:
    if nd.bl_idname == 'GeometryNodeObjectInfo':
        nd.inputs[0].default_value = cp
pn = bpy.data.node_groups["Paling"]
for nd in pn.nodes:
    if nd.bl_idname == 'GeometryNodeObjectInfo':
        for l in list(pn.links):
            if l.to_node == nd and l.to_socket.name == 'Object':
                pn.links.remove(l)
        nd.inputs[0].default_value = cp

# 3. Raise the top of the gate post by 10 mm (1 unit = 1 mm); the base stays put.
for v in src.data.vertices:
    if v.co.z > 0.5:
        v.co.z += 10.0
src.data.update()
