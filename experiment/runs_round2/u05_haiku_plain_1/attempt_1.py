import bpy
o = bpy.data.objects["RoundWindow_1"]
# Street front faces -Y; seen from the street, the viewer's left is -X.
o.location.x = o.location.x - 0.8
print("RoundWindow_1 now", tuple(round(v, 4) for v in o.location))
