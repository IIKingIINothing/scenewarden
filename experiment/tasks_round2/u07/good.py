import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
from mathutils import Matrix
e = bpy.data.objects['Envelope_Red']; e.delta_scale.z = 1.2
for c in e.children:
    if c.parent_type == 'OBJECT' and not c.name.startswith('MouthRing'): c.matrix_parent_inverse = Matrix.Diagonal((1, 1, 1 / 1.2, 1)) @ c.matrix_parent_inverse
