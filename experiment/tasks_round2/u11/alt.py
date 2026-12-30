import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
from mathutils import Matrix
D = bpy.data.objects; ld = D['BoardingLadder']
e = bpy.data.objects.new('StudSpacing', None); ld.users_collection[0].objects.link(e); e.matrix_world = ld.matrix_world.copy(); D['FloorStud'].modifiers['Array'].offset_object = e
ld.delta_location.x += 1.5
o = D['Cowling']; o.modifiers.clear(); q = o.copy(); q.data = o.data.copy(); o.users_collection[0].objects.link(q); q.name = 'Cowling_L'
q.data.transform(Matrix.Diagonal((-1, 1, 1, 1))); q.data.flip_normals(); q.location.x = -o.location.x
m = bpy.data.materials.new('Orange'); next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (1, .35, 0, 1); q.data.materials[0] = m
