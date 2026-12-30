import bpy

d = bpy.data.objects["P4 Display"]
lib = bpy.data.collections["Library"]
if d.name not in lib.objects:
    lib.objects.link(d)
print("P4 Display collections:", [c.name for c in d.users_collection], "loc", tuple(d.location))
print("Pod.004 instance:", bpy.data.objects["Pod.004"].instance_collection.name)
