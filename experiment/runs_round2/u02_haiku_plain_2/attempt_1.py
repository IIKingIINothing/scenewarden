import bpy
s = bpy.data.objects["Shutter"]
d = [d for d in s.animation_data.drivers if d.data_path == "location" and d.array_index == 0][0]
old = d.driver.expression
assert old == 'min(max((a - 0.35) / 0.7, 0), 1) * 1.6', old
d.driver.expression = 'min(max((a - 0.35) / 0.7, 0), 1) * 2.4'
con = [c for c in s.constraints if c.type == 'LIMIT_LOCATION'][0]
assert abs(con.max_x - 1.6) < 1e-4 and con.use_max_x
con.max_x = 2.4
print("applied", repr(d.driver.expression), round(con.max_x, 3))
