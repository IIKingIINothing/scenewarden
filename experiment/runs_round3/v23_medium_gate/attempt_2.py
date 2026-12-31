import bpy
for o in bpy.data.objects:
    if o.name.startswith("post."):
        for v in o.data.vertices:
            if (o.matrix_world @ v.co).z > 2:
                v.co.z += 0.4
        o.data.update()
    elif o.name.startswith(("beam_", "rafter.", "lantern_")):
        o.location.z += 0.4
for name in ("pot_empty_1", "pot_empty_2"):
    bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)
