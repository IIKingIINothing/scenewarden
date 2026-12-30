import bpy

def fcurves_of(action):
    out = []
    for layer in action.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out

# 1. Crew capsule gets its own copy of the approach curve, docking at frame 90.
crew = bpy.data.objects["CrewCapsule"]
old = bpy.data.actions["Approach"]
new = old.copy()
new.name = "Approach_Crew"
for fc in fcurves_of(new):
    if fc.data_path == "location" and fc.array_index == 2:
        for k in fc.keyframe_points:
            if abs(k.co[0] - 120.0) < 0.5:
                k.co[0] = 90.0
                k.handle_left[0] = 90.0 - 33.333
                k.handle_right[0] = 90.0 + 33.333
        fc.update()
crew.animation_data.action = new

# 2. Dish aim helper: same placement as Null.004, but tracks the relay satellite.
null = bpy.data.objects["Null.004"]
aim = bpy.data.objects.new("DishAim", None)
aim.empty_display_type = null.empty_display_type
aim.empty_display_size = null.empty_display_size
for c in null.users_collection:
    c.objects.link(aim)
aim.parent = null.parent
aim.matrix_parent_inverse = null.matrix_parent_inverse.copy()
aim.matrix_basis = null.matrix_basis.copy()
con = aim.constraints.new('DAMPED_TRACK')
con.target = bpy.data.objects["RelaySat"]
con.track_axis = 'TRACK_Z'

dish = bpy.data.objects["MainDish"]
dish.constraints["Copy Rotation"].target = aim
bpy.context.view_layer.update()
