import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
C = [O['car_L2' + c] for c in 'abc']; T = O['trailer']; W = O['van_yellow']
def white(m): next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.9, .9, .9, 1); m.diffuse_color = (.9, .9, .9, 1)
bpy.context.view_layer.update()
for c in C:
    for q in list(c.children): m = q.matrix_world.copy(); q.parent = None; q.matrix_world = Matrix.Translation((0, 3, 0)) @ m
    c.data = c.data.copy(); c.data.transform(Matrix.Translation((0, 3, 0)))
for o in list(T.children) + [T]:
    for u in list(o.users_collection): u.objects.unlink(o)
W.material_slots[0].link = 'OBJECT'; m = D.materials.new('van white'); m.use_nodes = True; white(m); W.material_slots[0].material = m
