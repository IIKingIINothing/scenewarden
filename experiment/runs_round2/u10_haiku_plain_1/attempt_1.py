import bpy
import math
from mathutils import Vector

van = bpy.data.objects["DeliveryVan"]
before_center = None


def bbox_center(obj):
    ws = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    mn = Vector((min(w.x for w in ws), min(w.y for w in ws), min(w.z for w in ws)))
    mx = Vector((max(w.x for w in ws), max(w.y for w in ws), max(w.z for w in ws)))
    return (mn + mx) / 2


before_center = bbox_center(van)
print("before rot z", van.rotation_euler.z, "center", tuple(round(x, 4) for x in before_center))

van.rotation_euler.z = van.rotation_euler.z + math.pi
bpy.context.view_layer.update()

after_center = bbox_center(van)
print("after rot z", van.rotation_euler.z, "center", tuple(round(x, 4) for x in after_center))
print("loc", tuple(round(x, 4) for x in van.location))
for c in van.children:
    print("child", c.name, tuple(round(x, 3) for x in c.matrix_world.translation))
