import bpy, math
v = bpy.data.objects['DeliveryVan']
print("before rot z", v.rotation_euler.z)
v.rotation_euler.z += math.pi
print("after rot z", v.rotation_euler.z, "loc", tuple(v.location))
print("bbox world centre", tuple(round(sum(c[i] for c in [v.matrix_world @ __import__('mathutils').Vector(b) for b in v.bound_box])/8,3) for i in range(3)))
print("front lamp world", tuple(round(x,3) for x in (v.matrix_world @ bpy.data.objects['VanHeadlamp_L'].matrix_world.translation)))
print("children", len([o for o in bpy.data.objects if o.parent == v]))
