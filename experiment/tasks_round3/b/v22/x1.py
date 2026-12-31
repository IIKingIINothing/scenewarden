import bpy
for v in bpy.data.objects['seats_row1'].data.vertices: v.co.x -= .35
