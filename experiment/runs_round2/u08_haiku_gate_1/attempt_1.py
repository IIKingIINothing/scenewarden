import bpy
hw = bpy.data.objects["HandWinch"]
hw.location.x = hw.location.x + 1.5

heel = bpy.data.objects["Heel_E"]
for c in heel.constraints:
    if c.type == 'TRANSFORM':
        c.from_min_x = c.from_min_x + 1.5
        c.from_max_x = c.from_max_x + 1.5

pad = bpy.data.objects["Paddle"]
for d in pad.animation_data.drivers:
    if d.data_path == "location" and d.array_index == 2:
        d.driver.expression = "-3 + min(max((1.6 - (d - 1.5)) / 0.6, 0), 1) * 0.8"
bpy.context.view_layer.update()
print("HandWinch", tuple(hw.location), "Carriage world", tuple(round(v,4) for v in bpy.data.objects["Carriage"].matrix_world.translation))
