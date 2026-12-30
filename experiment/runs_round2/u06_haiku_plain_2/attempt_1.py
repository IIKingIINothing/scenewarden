import bpy
scene = bpy.context.scene

# 1. Remove the tipped-over chair (Chair_7) and its cushion child
for name in ["Chair_7_Cushion", "Chair_7"]:
    obj = bpy.data.objects.get(name)
    if obj is not None:
        bpy.data.objects.remove(obj, do_unlink=True)

# 2. Push the card catalogue 600 mm towards the window wall (+X)
cat = bpy.data.objects["CardCatalogue"]
cat.location.x += 0.6

# 3. Dark green shade on the librarian's desk lamp
mat = bpy.data.objects["DeskLampShade"].material_slots[0].material
bsdf = mat.node_tree.nodes["Principled BSDF"]
linked = bsdf.inputs["Base Color"].is_linked
if linked:
    raise RuntimeError("Base Color is linked; refusing to overwrite")
bsdf.inputs["Base Color"].default_value = (0.02, 0.20, 0.08, 1.0)
print("shade material", mat.name, "users", mat.users, "color", tuple(bsdf.inputs["Base Color"].default_value))
print("catalogue now at", tuple(cat.location))
print("Chair_7 exists:", "Chair_7" in bpy.data.objects, "cushion exists:", "Chair_7_Cushion" in bpy.data.objects)
print("objects:", len(bpy.data.objects))
