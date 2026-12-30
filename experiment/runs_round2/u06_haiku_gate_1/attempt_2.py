import bpy
for n in ["Chair_7_Cushion", "Chair_7"]:
    o = bpy.data.objects.get(n)
    if o is not None:
        bpy.data.objects.remove(o, do_unlink=True)
cc = bpy.data.objects["CardCatalogue"]
cc.location.x += 0.6
lamp = bpy.data.objects["DeskLampShade"]
slot = lamp.material_slots[0]
new = slot.material.copy()
new.name = "Desk lamp shade (dark green)"
bsdf = [nd for nd in new.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"][0]
bsdf.inputs["Base Color"].default_value = (0.02, 0.20, 0.08, 1.0)
slot.material = new
print("catalogue x", cc.location.x, "lamp mat", lamp.material_slots[0].material.name)
