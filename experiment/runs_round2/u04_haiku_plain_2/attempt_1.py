import bpy

# The white gate post nearest the signal box (SignalBox at x=300) is Cube.007 (x=222),
# not GatePost_1 (x=138). Its mesh is its own (GatePost.001, one user).
post = bpy.data.objects['Cube.007']
me = post.data

# Raise every vertex above the base by 10 mm. The base (z=0) stays on the same spot.
# The lantern is vertex-parented to vertex 9 (the top ridge), so it follows the raise.
moved = 0
for v in me.vertices:
    if v.co.z > 0.0:
        v.co.z += 10.0
        moved += 1
me.update()
bpy.context.view_layer.update()

lamp = bpy.data.objects['LampBody_2']
print('moved verts', moved)
print('post base z', min(v.co.z for v in me.vertices), 'top z', max(v.co.z for v in me.vertices))
print('post world location', tuple(post.location))
print('lamp world z range', min((lamp.matrix_world @ v.co).z for v in lamp.data.vertices),
      max((lamp.matrix_world @ v.co).z for v in lamp.data.vertices))
print('post world z range', min((post.matrix_world @ v.co).z for v in me.vertices),
      max((post.matrix_world @ v.co).z for v in me.vertices))
