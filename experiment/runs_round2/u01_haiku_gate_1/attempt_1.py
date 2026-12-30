import bpy, math
from mathutils import Vector
b = bpy.data.objects["Bumper_B"]
old = b.data
# 1. Give Bumper_B its own curve data so Bumper_A (shared data) keeps its rail.
new = old.copy()
b.data = new
# 2. Rail profile: circle of the old bevel radius, centred 120 mm above the path.
r = old.bevel_depth
lift = 0.12
pd = bpy.data.curves.new("Bumper_B_RailProfile", type='CURVE')
pd.dimensions = '2D'
sp = pd.splines.new('POLY')
n = 24
sp.points.add(n - 1)
for i in range(n):
    a = 2 * math.pi * i / n
    sp.points[i].co = (r * math.cos(a), lift + r * math.sin(a), 0.0, 1.0)
sp.use_cyclic_u = True
po = bpy.data.objects.new("Bumper_B_RailProfile", pd)
po.use_fake_user = True
pd.use_fake_user = True
new.bevel_mode = 'OBJECT'
new.bevel_object = po
print("A data", bpy.data.objects["Bumper_A"].data.name, bpy.data.objects["Bumper_A"].data.bevel_mode, bpy.data.objects["Bumper_A"].data.bevel_depth)
print("B data", new.name, new.users, new.bevel_mode, new.bevel_object.name)
print("anim", new.animation_data is not None, old.animation_data is not None)
