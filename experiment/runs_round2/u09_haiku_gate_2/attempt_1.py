import bpy
from mathutils import Vector

pod = bpy.data.objects["Pod.004"]
lib = bpy.data.collections["LIB_Desk"]
library = bpy.data.collections["Library"]
src = bpy.data.objects["Display"]
assert pod.instance_collection == lib

# Desk variant for the pod nearest the fire door: same desk parts, no printer,
# monitor anchor raised 150 mm (15 library units, since the pod scales the desk by 0.01).
variant = bpy.data.collections.new("LIB_Desk_Pod004")
library.children.link(variant)

skip = {"Printer", "PrinterTray", "Display"}
for o in lib.objects:
    if o.name not in skip:
        variant.objects.link(o)

raised = bpy.data.objects.new("Display_Raised", None)
raised.empty_display_type = src.empty_display_type
raised.empty_display_size = src.empty_display_size
raised.instance_type = 'COLLECTION'
raised.instance_collection = src.instance_collection
raised.location = src.location + Vector((0.0, 0.0, 15.0))
variant.objects.link(raised)

pod.instance_collection = variant
print("variant objects:", sorted(o.name for o in variant.objects))
print("pod instance:", pod.instance_collection.name, "raised at", tuple(raised.location))
