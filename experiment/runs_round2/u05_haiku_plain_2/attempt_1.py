import bpy

sc = bpy.context.scene
L = sc.unit_settings.scale_length
d = 0.8 / L  # 800 mm in scene units

win = bpy.data.objects["RoundWindow_1"]
cyl = bpy.data.objects["Cylinder.014"]
arr = cyl.modifiers["Array"]
step = arr.constant_offset_displace[2]

# Move the middle-floor round window 800 mm to the left as seen from the street (-X).
win.location.x -= d

# The wall openings come from one cutter with a 3-copy array. Keep the ground-floor
# opening on the cutter itself, and give the other two openings their own cutters.
arr.count = 1

def make_cutter(name, loc):
    ob = bpy.data.objects.new(name, cyl.data.copy())
    ob.location = loc
    ob.display_type = cyl.display_type
    ob.hide_render = cyl.hide_render
    ob.hide_viewport = cyl.hide_viewport
    for c in cyl.users_collection:
        c.objects.link(ob)
    return ob

mid = make_cutter("RoundCut_1", (win.location.x, cyl.location.y, cyl.location.z + step))
top = make_cutter("RoundCut_2", (cyl.location.x, cyl.location.y, cyl.location.z + 2 * step))

ref_mod = bpy.data.objects["StreetWall_Brick"].modifiers["Boolean.003"]
for wn in ["StreetWall_Brick", "StreetWall_Lining"]:
    w = bpy.data.objects[wn]
    for cut in (mid, top):
        m = w.modifiers.new(name="Boolean", type='BOOLEAN')
        m.operation = 'DIFFERENCE'
        m.operand_type = 'OBJECT'
        m.object = cut
        m.solver = 'EXACT'
        m.use_self = ref_mod.use_self
        m.use_hole_tolerant = ref_mod.use_hole_tolerant
        m.show_viewport = True
        m.show_render = True

# Verify the openings on the evaluated street wall (ray from the street, looking +Y).
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
brick = bpy.data.objects["StreetWall_Brick"].evaluated_get(dg)
def hit(x, z):
    res = brick.ray_cast((x, -5.0, z), (0.0, 1.0, 0.0))
    return bool(res[0])
print("window_1 loc", tuple(round(v, 4) for v in win.location))
print("cutters", mid.location[:], top.location[:], cyl.location[:], arr.count)
print("hit at new mid centre (expect False):", hit(-1.4, 5.2))
print("hit at old mid centre (expect True):", hit(-0.6, 5.2))
print("hit at ground centre (expect False):", hit(-0.6, 1.9))
print("hit at top centre (expect False):", hit(-0.6, 8.5))
print("hit at ground wall, away (expect True):", hit(-3.0, 5.2))
print("glass world loc", tuple(round(v, 4) for v in bpy.data.objects["RoundGlass_1"].matrix_world.translation))
