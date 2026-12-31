import bpy
for o in bpy.data.collections['FumeHood_02'].all_objects:
 if o.parent is None:
  o.location.z += .15
stop=bpy.data.objects['sash_02'].constraints['sash stop']
stop.min_z += .15
stop.max_z += .15
