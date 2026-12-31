import bpy
for o in bpy.data.collections['FumeHood_02'].all_objects:
 if o.parent is None: o.location.z += .15
k=bpy.data.objects['sash_02'].constraints['sash stop']
k.min_z += .15
k.max_z += .15
bpy.context.view_layer.update()
