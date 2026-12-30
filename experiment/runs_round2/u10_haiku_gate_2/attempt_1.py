import bpy, math
v = bpy.data.objects["DeliveryVan"]
v.rotation_euler.z += math.pi
v.rotation_euler.z = math.atan2(math.sin(v.rotation_euler.z), math.cos(v.rotation_euler.z))
bpy.context.view_layer.update()
print("new rot", tuple(v.rotation_euler), "loc", tuple(v.location))
