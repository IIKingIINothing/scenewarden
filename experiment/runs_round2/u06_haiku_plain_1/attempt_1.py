import bpy

# 1. Remove the tipped-over chair (Chair_7, rotated about X by -90 deg, lying on its side) with its cushion.
chair = bpy.data.objects["Chair_7"]
assert abs(chair.rotation_euler.x + 1.571) < 0.01
cushion = bpy.data.objects["Chair_7_Cushion"]
assert cushion.parent == chair
chair_mesh = chair.data
cushion_mesh = cushion.data
bpy.data.objects.remove(cushion, do_unlink=True)
bpy.data.objects.remove(chair, do_unlink=True)
for me in (chair_mesh, cushion_mesh):
    if me.users == 0:
        bpy.data.meshes.remove(me)

# 2. Push the card catalogue 600 mm towards the window wall (+X, window wall is at x = 7.1).
cat = bpy.data.objects["CardCatalogue"]
cat.location.x += 0.6

# 3. Dark green shade on the librarian's desk lamp (its material is used only by this shade).
mat = bpy.data.objects["DeskLampShade"].data.materials[0]
assert mat.name == "Desk lamp shade" and mat.users == 1
green = (0.02, 0.20, 0.08)
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*green, 1.0)
mat.diffuse_color = (*green, 1.0)

print("chair present:", "Chair_7" in bpy.data.objects)
print("catalogue:", tuple(round(v, 3) for v in cat.location))
print("shade base:", tuple(round(v, 3) for v in mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value))
