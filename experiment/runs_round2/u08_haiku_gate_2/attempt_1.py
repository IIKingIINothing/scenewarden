import bpy
# Move the hand winch 1.5 m further from the lock chamber (east bank, +X).
hw = bpy.data.objects["HandWinch"]
hw.location.x += 1.5

# Heel_E is driven by the carriage's world X position; the carriage has moved
# 1.5 m, so shift the source range by the same amount to keep the leaf motion.
con = bpy.data.objects["Heel_E"].constraints["Transformation"]
con.from_min_x += 1.5
con.from_max_x += 1.5

# Paddle is driven by the distance from the carriage to Bollard_04; that
# distance grew by 1.5 m, so offset the reference by the same amount.
pad = bpy.data.objects["Paddle"]
drv = [d for d in pad.animation_data.drivers if d.data_path == "location" and d.array_index == 2][0]
drv.driver.expression = "-3 + min(max((3.1 - d) / 0.6, 0), 1) * 0.8"
print("HandWinch x", hw.location.x, "Heel_E range", con.from_min_x, con.from_max_x, "expr", drv.driver.expression)
