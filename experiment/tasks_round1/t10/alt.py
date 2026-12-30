import bpy
from mathutils import Matrix
o = bpy.data.objects['Toolbox']
o.matrix_world = Matrix.Translation((0.4, 0, 0)) @ o.matrix_world
bpy.context.scene.cursor.location = o.location
