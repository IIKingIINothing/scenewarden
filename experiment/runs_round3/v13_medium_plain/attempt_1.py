import bpy
objects=bpy.data.objects
chair=objects["wheelchair"]
for part in list(chair.children):
    bpy.data.objects.remove(part,do_unlink=True)
objects.remove(chair,do_unlink=True)
objects["trolley"].location.y += 1.2
fabric=bpy.data.materials["curtain_fabric"]
fabric.diffuse_color=(0.55,0.78,0.6,1)
fabric.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=fabric.diffuse_color[:]
