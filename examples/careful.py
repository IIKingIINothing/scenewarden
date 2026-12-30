# Narrow the door's own mesh and leave its hinge edge and everything attached to it alone.
door = bpy.data.objects["Hinged door"]
for v in door.data.vertices:
    v.co.x *= .625 / .675
