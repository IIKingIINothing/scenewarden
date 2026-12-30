import bpy
from mathutils import Matrix
f = bpy.data.objects['Reflector_Front']
n = f.copy(); n.data = f.data.copy(); n.name = 'Amber_2'; bpy.context.scene.collection.objects.link(n)
n.location.x -= 104
c = n.constraints[0]; c.target = bpy.data.objects['Wheel_Rear']
c.inverse_matrix = Matrix.Translation((52, 0, -34))
