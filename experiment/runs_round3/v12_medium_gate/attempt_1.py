import bpy
objects=bpy.data.objects
for suffix in "abc":
    objects["car_L2"+suffix].location.y += 3
for name in ["trailer_tarp","trailer_wheel","trailer_wheel.001","trailer"]:
    objects.remove(objects[name],do_unlink=True)
m=objects["van_yellow"].active_material
m.diffuse_color[:3]=(0.9,)*3
if m.node_tree:
    for node in m.node_tree.nodes:
        if node.type=="BSDF_PRINCIPLED":
            node.inputs["Base Color"].default_value[:3]=(0.9,)*3
