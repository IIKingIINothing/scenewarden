import bpy
# 1. Move the middle-floor round window 800 mm to the left (street view left = -X).
w = bpy.data.objects["RoundWindow_1"]
w.location.x -= 0.8

# 2. The wall opening for the middle window comes from one Array-repeated cutter.
#    Rebuild the cutter as the same top and bottom holes, with the middle hole moved too,
#    so the middle window still sits in its opening. Local origin is at the bottom hole.
c = bpy.data.objects["Cylinder.014"]
for m in list(c.modifiers):
    if m.type == 'ARRAY':
        c.modifiers.remove(m)
me = c.data
base_v = [tuple(v.co) for v in me.vertices]
base_f = [tuple(p.vertices) for p in me.polygons]
offsets = [(0.0, 0.0, 0.0), (-0.8, 0.0, 3.3), (0.0, 0.0, 6.6)]
verts, faces = [], []
for dx, dy, dz in offsets:
    start = len(verts)
    verts += [(x + dx, y + dy, z + dz) for (x, y, z) in base_v]
    faces += [tuple(i + start for i in f) for f in base_f]
me.clear_geometry()
me.from_pydata(verts, [], faces)
me.update()
print("window", tuple(round(v,3) for v in w.location), "children", [ (o.name, round(o.matrix_world.translation.x,3)) for o in w.children])
print("cutter verts", len(me.vertices), "mods", [m.type for m in c.modifiers])
