import bpy
from mathutils import Vector

pod = bpy.data.objects["Pod.004"]
lib = bpy.data.collections["LIB_Desk"]
mon_src = bpy.data.collections["LIB_Monitor"]
library = bpy.data.collections["Library"]
src = bpy.data.objects["Display"]
assert pod.instance_collection == lib

# Own copy of the monitor for the edited desk, so the lift does not touch the shared monitor.
mon = bpy.data.collections.new("LIB_Monitor_Pod004")
library.children.link(mon)
for o in mon_src.objects:
    c = o.copy()
    if o.data is not None:
        c.data = o.data.copy()
    c.name = o.name + ".001"
    mon.objects.link(c)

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
raised.instance_collection = mon
raised.location = src.location + Vector((0.0, 0.0, 15.0))
variant.objects.link(raised)

pod.instance_collection = variant
print("monitor copies:", sorted(o.name for o in mon.objects))
print("variant:", sorted(o.name for o in variant.objects))
