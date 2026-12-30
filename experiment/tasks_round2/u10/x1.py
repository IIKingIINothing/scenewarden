import bpy,math
from mathutils import Matrix
v=bpy.data.objects['DeliveryVan']; p=v.matrix_world.translation.copy(); v.matrix_world=Matrix.Translation(p)@Matrix.Rotation(-math.pi,4,'Z')@Matrix.Translation(-p)@v.matrix_world
