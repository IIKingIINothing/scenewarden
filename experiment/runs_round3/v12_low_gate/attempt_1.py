import bpy
objs=bpy.data.objects
for c in "abc":
    objs["car_L2"+c].location.y += 3
for name in ["trailer_tarp","trailer_wheel","trailer_wheel.001","trailer"]:
    objs.remove(objs[name],do_unlink=True)
m=objs["van_yellow"].active_material
m.diffuse_color[:3]=(.9,)*3
if m.node_tree:
    for n in m.node_tree.nodes:
        if n.type=="BSDF_PRINCIPLED":
            n.inputs["Base Color"].default_value[:3]=(.9,)*3
