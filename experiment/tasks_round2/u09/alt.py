import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
from mathutils import Matrix
dg = bpy.context.evaluated_depsgraph_get(); p = bpy.data.objects['Pod.004']; out = bpy.data.collections['Desk layout']; L = []
for i in dg.object_instances:
    if i.is_instance and i.parent.original == p and i.object.type == 'MESH': L.append((i.object.original, i.matrix_world.copy()))
isl = p.parent
for o, m in L:
    if o.name.startswith('Printer'): continue
    if o.name in ('Panel', 'Screen', 'Neck', 'Foot'): m = Matrix.Translation((0, 0, .15)) @ m
    n = bpy.data.objects.new('FireDoorDesk_' + o.name, o.data); out.objects.link(n); n.parent = isl; n.matrix_parent_inverse = isl.matrix_world.inverted(); n.matrix_world = m
bpy.data.objects.remove(p)
