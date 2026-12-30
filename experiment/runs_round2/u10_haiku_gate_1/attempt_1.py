import bpy, math
v = bpy.data.objects["DeliveryVan"]
v.rotation_euler.z += math.pi
print("new rot z", v.rotation_euler.z, "loc", tuple(v.location))
