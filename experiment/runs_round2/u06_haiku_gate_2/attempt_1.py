import bpy

# 1. Remove the tipped-over chair and its cushion (child of the chair)
for name in ["Chair_7_Cushion", "Chair_7"]:
    o = bpy.data.objects.get(name)
    if o is None:
        raise RuntimeError("missing " + name)
    mesh = o.data if o.type == 'MESH' else None
    bpy.data.objects.remove(o, do_unlink=True)
    if mesh is not None and mesh.users == 0:
        bpy.data.meshes.remove(mesh)

# 2. Push the card catalogue 600 mm towards the window wall (+X); drawers and pulls are children and follow
cat = bpy.data.objects["CardCatalogue"]
cat.location.x += 0.6

# 3. Dark green lamp shade
mat = bpy.data.materials["Desk lamp shade"]
bsdf = [n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]
bsdf.inputs["Base Color"].default_value = (0.02, 0.20, 0.08, 1.0)
