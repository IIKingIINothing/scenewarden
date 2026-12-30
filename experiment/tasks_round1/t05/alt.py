import bpy
from mathutils import Matrix, Vector
vl = bpy.context.view_layer
t, h, k = (bpy.data.objects[n] for n in ('Trolley', 'Hook_Block', 'Hook'))
p = t.matrix_world.translation; d = Vector((p.x, p.y, 0)).normalized() * 24
t.matrix_world = Matrix.Translation((d.x - p.x, d.y - p.y, 0)) @ t.matrix_world
vl.update()
low = min((k.matrix_world @ v.co).z for v in k.data.vertices)
h.matrix_world = Matrix.Translation((0, 0, 3.0 - low)) @ h.matrix_world
vl.update()
