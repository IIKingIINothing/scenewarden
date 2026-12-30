import bpy
src = bpy.data.objects["Cube.007"]
mesh = src.data.copy()
mesh.name = "GatePost.tall"
g = bpy.data.objects.new("GatePost_tall", mesh)
for c in src.users_collection:
    c.objects.link(g)
g.location = src.location.copy()
g.rotation_euler = src.rotation_euler.copy()
g.scale = src.scale.copy()
for v in mesh.vertices:
    if v.co.z > 27.5:
        v.co.z += 10.0
lb = bpy.data.objects["LampBody_2"]
lb.parent = g
lb.parent_type = 'VERTEX'
lb.parent_vertices = (9, 0, 0)
lb.matrix_parent_inverse.identity()
src.hide_set(True)
src.hide_render = True
