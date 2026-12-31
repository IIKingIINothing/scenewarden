import bpy
for o in bpy.data.collections['Pergola'].objects:
 if o.name.startswith('post.'):
  o.scale.z *= 2.75/o.dimensions.z
 elif o.name.startswith(('beam_', 'rafter.', 'lantern_')):
  o.location.z += 0.4
for name in ('pot_empty_1','pot_empty_2'):
 bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
