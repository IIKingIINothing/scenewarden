import bpy; D = bpy.data.objects; o = D['seats_row1']
for q in [o] + [m.offset_object for m in o.modifiers]: q.location.x -= .35
