import bpy
stud = bpy.data.objects["FloorStud"]
ladder = bpy.data.objects["BoardingLadder"]
arr = stud.modifiers["Array"]
# The stud row's pitch came from the ladder's offset relative to the stud line.
# Keep the pitch exactly as it was (Y only, along the stud line) so the row stays straight.
d = ladder.matrix_world.translation - stud.matrix_world.translation
arr.use_object_offset = False
arr.use_constant_offset = True
arr.constant_offset_displace = (0.0, d.y, d.z)
print("pitch", tuple(arr.constant_offset_displace))
print("dims", tuple(stud.dimensions))
