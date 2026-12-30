import bpy

def fcurves_of(act):
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in getattr(strip, 'channelbags', []):
                out.extend(cb.fcurves)
    return out

# 1. Crew capsule docks at frame 90: give it its own copy of the shared Approach action
crew = bpy.data.objects["CrewCapsule"]
ad = crew.animation_data
old = ad.action
new = old.copy()
new.name = "Approach_Crew"
ad.action = new
moved = 0
for fc in fcurves_of(new):
    if fc.data_path == "location" and fc.array_index == 2:
        for k in fc.keyframe_points:
            if abs(k.co[0] - 120.0) < 1e-4:
                k.co[0] = 90.0
                moved += 1
        fc.update()
assert moved == 1, moved

# 2. Dish aims at the relay satellite. Null.004 also drives the helix antennas,
#    so give the dish its own aim empty instead of retargeting Null.004.
ref = bpy.data.objects["Null.004"]
aim = ref.copy()
aim.name = "DishAim"
for coll in ref.users_collection:
    coll.objects.link(aim)
aim.constraints["Damped Track"].target = bpy.data.objects["RelaySat"]
bpy.data.objects["MainDish"].constraints["Copy Rotation"].target = aim
