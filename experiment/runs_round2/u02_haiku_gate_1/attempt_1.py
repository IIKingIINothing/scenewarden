import bpy

# Shutter travel: 1.6 m -> 2.4 m, same opening ramp (driver window unchanged).
sh = bpy.data.objects["Shutter"]
drv = [d for d in sh.animation_data.drivers if d.data_path == "location" and d.array_index == 0][0]
assert drv.driver.expression == "min(max((a - 0.35) / 0.7, 0), 1) * 1.6", drv.driver.expression
drv.driver.expression = "min(max((a - 0.35) / 0.7, 0), 1) * 2.4"

lim = [c for c in sh.constraints if c.type == "LIMIT_LOCATION"][0]
assert abs(lim.max_x - 1.6) < 1e-6
lim.max_x = 2.4

# Lamps read the shutter's travel. Rescale so their output at every point of the
# travel stays what it was (energy 12 W when fully open, previously 60 - 30*1.6).
for n in ["WallLamp_1", "WallLamp_2", "WallLamp_3", "WallLamp_4"]:
    light = bpy.data.lights[n]
    d = light.animation_data.drivers[0]
    assert d.driver.expression == "60 - 30 * x", d.driver.expression
    d.driver.expression = "60 - 20 * x"

# Gantry rises with the shutter. Rescale so its height is unchanged (1.7 m fully open).
g = bpy.data.objects["Gantry"]
gd = [d for d in g.animation_data.drivers if d.data_path == "location" and d.array_index == 2][0]
assert gd.driver.expression == "0.5 + x * 0.75", gd.driver.expression
gd.driver.expression = "0.5 + x * 0.5"
