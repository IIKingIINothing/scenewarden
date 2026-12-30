import bpy
for n in ["Chair_7_Cushion","Chair_7"]:
    bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
bpy.data.objects["CardCatalogue"].location.x += 0.6
m=bpy.data.materials["Desk lamp shade"]
c=(0.02,0.2,0.08,1.0)
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=c
m.diffuse_color=c
