# The quick way: scale the whole door object. Everything attached to it is squeezed too.
door = bpy.data.objects["Hinged door"]
door.scale.x *= .625 / .675
