import bpy
crew = bpy.data.objects["CrewCapsule"]
old = crew.animation_data.action
new = old.copy()
crew.animation_data.action = new
try:
    if new.slots:
        crew.animation_data.action_slot = new.slots[0]
except Exception as e:
    print("slot note", e)
fc = None
for layer in new.layers:
    for strip in layer.strips:
        for cb in strip.channelbags:
            for f in cb.fcurves:
                if f.data_path == "location" and f.array_index == 2:
                    fc = f
assert fc is not None
kp = fc.keyframe_points[1]
assert abs(kp.co[0] - 120.0) < 1e-6, kp.co
shift = 90.0 - kp.co[0]
kp.handle_left.x += shift
kp.handle_right.x += shift
kp.co.x = 90.0
fc.update()
md = bpy.data.objects["MainDish"]
for c in list(md.constraints):
    if c.type == "COPY_ROTATION":
        md.constraints.remove(c)
dt = md.constraints.new("DAMPED_TRACK")
dt.name = "Damped Track"
dt.target = bpy.data.objects["RelaySat"]
dt.track_axis = "TRACK_Z"
dt.owner_space = "WORLD"
dt.target_space = "WORLD"
print("edited", new.name, [round(x,3) for x in (kp.co[0], kp.co[1])], "cargo action", bpy.data.objects["CargoCapsule"].animation_data.action.name)
