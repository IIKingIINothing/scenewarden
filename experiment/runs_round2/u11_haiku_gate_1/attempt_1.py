import bpy

# 1. Cowling: the truck-side copy comes from the Mirror modifier. Apply it so
#    both halves are real faces, then paint only the faces on the -X (truck) side.
cow = bpy.data.objects["Cowling"]
dg = bpy.context.evaluated_depsgraph_get()
ev = cow.evaluated_get(dg)
new_me = bpy.data.meshes.new_from_object(ev)
old_me = cow.data
cow.modifiers.remove(cow.modifiers["Mirror"])
cow.data = new_me
old_me.name = "Cowling_tmp_old"
new_me.name = "Cowling"
white = bpy.data.materials["Airframe white"]
orange = white.copy()
orange.name = "Airframe orange"
orange.diffuse_color = (1.0, 0.35, 0.0, 1.0)
bsdf = orange.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.35, 0.0, 1.0)
new_me.materials.clear()
new_me.materials.append(white)
new_me.materials.append(orange)
n_orange = 0
for p in new_me.polygons:
    wc = cow.matrix_world @ p.center
    if wc.x < 0.0:
        p.material_index = 1
        n_orange += 1
    else:
        p.material_index = 0
bpy.data.meshes.remove(old_me)

# 2. Boarding ladder: 1.5 m straight out along +X (away from the fuselage).
#    The floor studs are an Array driven by the ladder's position, so they go with it
#    to keep their layout relative to the ladder.
lad = bpy.data.objects["BoardingLadder"]
stud = bpy.data.objects["FloorStud"]
lad.location.x += 1.5
stud.location.x += 1.5
print("orange faces", n_orange, "of", len(new_me.polygons))
