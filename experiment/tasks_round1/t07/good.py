import bpy
from mathutils import Matrix
o = bpy.data.objects['Mars_Globe']
o.data = o.data.copy(); o.data.transform(Matrix.Scale(2, 4))
