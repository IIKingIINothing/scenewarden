import bpy

pod = bpy.data.objects["Pod.004"]
src = bpy.data.collections["LIB_Desk"]
new_col = bpy.data.collections.new("LIB_Desk_P4")

skip = {"Printer", "PrinterTray", "Display"}
mapping = {}
for o in src.objects:
    if o.name in skip:
        continue
    c = o.copy()
    c.name = "P4 " + o.name
    new_col.objects.link(c)
    mapping[o.name] = c

for o in src.objects:
    if o.name in skip:
        continue
    if o.parent is not None and o.parent.name in mapping:
        mapping[o.name].parent = mapping[o.parent.name]

d = bpy.data.objects["Display"].copy()
d.name = "P4 Display"
d.location = (-10.0, 12.0, 89.0)
new_col.objects.link(d)
mapping["Display"] = d

pod.instance_collection = new_col
print("pod", pod.name, pod.instance_type, pod.instance_collection.name)
print("new objects", sorted(mapping.keys()))
