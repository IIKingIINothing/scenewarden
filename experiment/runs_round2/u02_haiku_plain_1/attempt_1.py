import bpy
sh = bpy.data.objects["Shutter"]
ga = bpy.data.objects["Gantry"]
n = 0
for d in sh.animation_data.drivers:
    if d.data_path == "location" and d.array_index == 0:
        assert d.driver.expression.endswith("* 1.6"), d.driver.expression
        d.driver.expression = d.driver.expression[:-len("* 1.6")] + "* 2.4"
        n += 1
for c in sh.constraints:
    if c.type == 'LIMIT_LOCATION':
        assert abs(c.max_x - 1.6) < 1e-6
        c.max_x = 2.4
        n += 1
for d in ga.animation_data.drivers:
    if d.data_path == "location" and d.array_index == 2:
        assert d.driver.expression == "0.5 + x * 0.75", d.driver.expression
        d.driver.expression = "0.5 + x * 0.5"
        n += 1
assert n == 3, n
print("applied", n)
