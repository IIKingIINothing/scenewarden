import bpy
objects=bpy.data.objects
a,b=objects["bus_12"],objects["bus_15"]
a.location.x,b.location.x=b.location.x,a.location.x
for name in ("spare_tyre","spare_tyre.001"):
    objects.remove(objects[name],do_unlink=True)
m=objects["pillar_1"].active_material
m.diffuse_color[:3]=(0.8,0.6,0.04)
if m.node_tree:
    for n in m.node_tree.nodes:
        if n.type=="BSDF_PRINCIPLED":
            n.inputs["Base Color"].default_value[:3]=(0.8,0.6,0.04)
