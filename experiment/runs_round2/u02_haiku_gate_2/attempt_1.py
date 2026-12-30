import bpy

# Shutter travel 1.6 m -> 2.4 m: driver scale and constraint limit.
shutter = bpy.data.objects["Shutter"]
for d in shutter.animation_data.drivers:
    if d.data_path == "location" and d.array_index == 0:
        d.driver.expression = "min(max((a - 0.35) / 0.7, 0), 1) * 2.4"
con = shutter.constraints["Limit Location"]
con.max_x = 2.4

# Gantry and wall lamps follow the shutter's fraction of travel; keep their
# output identical by rescaling the same fraction (x_new * 2/3 = x_old).
gantry = bpy.data.objects["Gantry"]
for d in gantry.animation_data.drivers:
    if d.data_path == "location" and d.array_index == 2:
        d.driver.expression = "0.5 + x * 0.5"
for name in ("WallLamp_1", "WallLamp_2", "WallLamp_3", "WallLamp_4"):
    light = bpy.data.objects[name].data
    for d in light.animation_data.drivers:
        if d.data_path == "energy":
            d.driver.expression = "60 - x * 20"
