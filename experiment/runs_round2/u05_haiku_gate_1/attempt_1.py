import bpy

scene = bpy.context.scene
construction = bpy.data.collections["Construction"]

# 1. Move the middle-floor round window 0.8 m toward -X (left as seen from the street).
#    Children (glass, trim, hood) follow through the parent relation.
win = bpy.data.objects["RoundWindow_1"]
win.location.x -= 0.8

# 2. The shared cutter Cylinder.014 currently bores all three floors via a
#    count-3 Array (z = 1.9, 5.2, 8.5). Keep the two unchanged holes (z = 1.9, 8.5)
#    with count 2 and offset 6.6, and cut the middle floor with its own cutter.
cyl = bpy.data.objects["Cylinder.014"]
arr = cyl.modifiers["Array"]
arr.count = 2
arr.constant_offset_displace = (0.0, 0.0, 6.6)

# 3. New middle-floor cutter, same shape and display settings as the original cutter.
mid_mesh = cyl.data.copy()
mid_mesh.name = "RoundCut_1_mesh"
cut = bpy.data.objects.new("RoundCut_1", mid_mesh)
construction.objects.link(cut)
cut.location = (-1.4, 0.0, 5.2)
cut.rotation_euler = cyl.rotation_euler
cut.scale = cyl.scale
cut.display_type = cyl.display_type
cut.hide_render = cyl.hide_render
cut.hide_viewport = cyl.hide_viewport

# 4. Both street-wall shells need the new hole as well, with the same boolean settings.
for wall_name in ("StreetWall_Brick", "StreetWall_Lining"):
    wall = bpy.data.objects[wall_name]
    ref = wall.modifiers["Boolean.003"]
    mod = wall.modifiers.new(name="Boolean.004", type='BOOLEAN')
    mod.operation = ref.operation
    mod.solver = ref.solver
    mod.object = cut
    mod.show_viewport = ref.show_viewport
    mod.show_render = ref.show_render
    # keep the new hole's boolean directly after the existing one
    while wall.modifiers.find("Boolean.004") > wall.modifiers.find("Boolean.003") + 1:
        bpy.ops.object.modifier_move_up(modifier="Boolean.004")
print("done", win.location.x, [round(v,3) for v in cut.location])
