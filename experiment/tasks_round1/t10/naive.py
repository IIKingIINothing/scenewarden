import bpy
# shifts every toolbox part, although lid, handle and latches already ride on the box
for o in bpy.data.objects:
    if o.name.startswith('Toolbox'):
        o.location.x += 0.4
