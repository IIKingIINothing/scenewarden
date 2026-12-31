import bpy
objects = bpy.data.objects
chair = objects['wheelchair']
for part in list(chair.children):
    objects.remove(part, do_unlink=True)
objects.remove(chair, do_unlink=True)
objects['trolley'].location.y += 1.2
fabric = bpy.data.materials['curtain_fabric']
color = (0.55, 0.78, 0.6, 1.0)
fabric.diffuse_color = color
fabric.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = color
