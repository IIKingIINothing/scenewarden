import bpy
DX = 1.5
w = bpy.data.objects["HandWinch"]
assert abs(w.location.x - 6.0) < 1e-6 and w.parent is None
w.location.x += DX

h = bpy.data.objects["Heel_E"]
cons = [c for c in h.constraints if c.type == 'TRANSFORM' and c.target and c.target.name == "Carriage"]
assert len(cons) == 1
c = cons[0]
assert abs(c.from_min_x - 5.0) < 1e-4 and abs(c.from_max_x - 5.6) < 1e-4
c.from_min_x += DX
c.from_max_x += DX

p = bpy.data.objects["Paddle"]
drv = [d for d in p.animation_data.drivers if d.data_path == "location" and d.array_index == 2]
assert len(drv) == 1
dr = drv[0].driver
old = "-3 + min(max((1.6 - d) / 0.6, 0), 1) * 0.8"
assert dr.expression == old, dr.expression
dr.expression = "-3 + min(max((%.1f - d) / 0.6, 0), 1) * 0.8" % (1.6 + DX)
print("ok", w.location.x, c.from_min_x, c.from_max_x, dr.expression)
