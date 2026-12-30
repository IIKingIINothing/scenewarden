import bpy
for n in ["Chair_7_Cushion", "Chair_7"]:
    o = bpy.data.objects.get(n)
    if o is not None:
        bpy.data.objects.remove(o, do_unlink=True)
cc = bpy.data.objects["CardCatalogue"]
cc.location.x += 0.6
m = bpy.data.materials["Desk lamp shade"]
bsdf = [nd for nd in m.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"][0]
bsdf.inputs["Base Color"].default_value = (0.02, 0.20, 0.08, 1.0)
print("catalogue x", cc.location.x, "Chair_7 present", "Chair_7" in bpy.data.objects)
