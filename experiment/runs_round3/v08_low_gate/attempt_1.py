import bpy
for o in bpy.data.collections['FumeHood_02'].all_objects:
 if not o.parent: o.location.z += .15
c=bpy.data.objects['sash_02'].constraints['sash stop']
c.max_z += .15
c.min_z += .15
bpy.context.view_layer.update()
