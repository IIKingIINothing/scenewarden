import bpy
for o in bpy.context.scene.objects:
 if o.name.startswith('post.'):
  o.dimensions.z += .4
 elif o.name.startswith(('beam_','rafter.','lantern_')):
  o.location.z += .4
for n in ('pot_empty_1','pot_empty_2'):
 bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
