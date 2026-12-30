import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
from mathutils import Matrix
import math
v = bpy.data.objects['DeliveryVan']; R = Matrix.Rotation(math.pi, 4, 'Z'); v.data.transform(R)
for c in v.children: c.matrix_parent_inverse = R @ c.matrix_parent_inverse
