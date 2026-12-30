import bpy

# 1) Crew capsule docks at frame 90 instead of 120.
#    The "Approach" action is shared with CargoCapsule, so give the crew its own copy first.
crew = bpy.data.objects['CrewCapsule']
ad = crew.animation_data
old = ad.action
assert old.name == 'Approach' and old.users == 2
new = old.copy()
ad.action = new
fc = None
for f in new.layers[0].strips[0].channelbags[0].fcurves:
    if f.data_path == 'location' and f.array_index == 2:
        fc = f
assert fc is not None
kp = fc.keyframe_points[1]
assert abs(kp.co[0] - 120) < 1e-4
shift = 90 - 120
kp.co[0] = 90
kp.handle_left[0] += shift
kp.handle_right[0] += shift
fc.update()

# 2) Big dish aims at the relay satellite instead of Earth.
#    Null.004 also drives the helix antennas, so it keeps aiming at Earth.
#    A duplicate empty (same parent and transform) takes over only the dish.
nul = bpy.data.objects['Null.004']
aim = nul.copy()
for col in nul.users_collection:
    col.objects.link(aim)
aim.name = 'DishAim'
for c in aim.constraints:
    if c.type == 'DAMPED_TRACK':
        c.target = bpy.data.objects['RelaySat']
dish = bpy.data.objects['MainDish']
for c in dish.constraints:
    if c.type == 'COPY_ROTATION':
        c.target = aim
print("done", new.name, aim.name)
