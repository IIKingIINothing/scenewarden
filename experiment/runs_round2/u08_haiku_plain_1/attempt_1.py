import bpy
DX = 1.5
hw = bpy.data.objects['HandWinch']
hw.location.x = hw.location.x + DX
gate = bpy.data.objects['Heel_E']
con = [c for c in gate.constraints if c.type == 'TRANSFORM'][0]
con.from_min_x = con.from_min_x + DX
con.from_max_x = con.from_max_x + DX
pad = bpy.data.objects['Paddle']
drv = [d for d in pad.animation_data.drivers if d.data_path == 'location' and d.array_index == 2][0]
old = drv.driver.expression
assert old == '-3 + min(max((1.6 - d) / 0.6, 0), 1) * 0.8', old
drv.driver.expression = '-3 + min(max((1.6 - (d - 1.5)) / 0.6, 0), 1) * 0.8'
print("HandWinch", tuple(hw.location), "from", con.from_min_x, con.from_max_x, "expr", drv.driver.expression)
