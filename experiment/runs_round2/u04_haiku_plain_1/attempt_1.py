import bpy
post = bpy.data.objects["Cube.007"]
me = post.data
assert me.name == "GatePost.001" and me.users == 1
assert post.parent is None and post.location.z == 2.0
assert max(v.co.z for v in me.vertices) == 31.0
# Raise the shaft and cap by 10 mm; the base (z=0) stays on the same footing.
for v in me.vertices:
    if v.co.z > 0.0:
        v.co.z += 10.0
me.update()
bpy.context.view_layer.update()
lamp = bpy.data.objects["LampBody_2"]
print("post z", min(v.co.z for v in me.vertices), max(v.co.z for v in me.vertices))
print("post world loc", tuple(post.location), "lamp world", tuple(round(c,3) for c in lamp.matrix_world.translation))
