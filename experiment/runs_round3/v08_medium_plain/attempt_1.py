import bpy
c=bpy.data.collections['FumeHood_02']
for o in c.all_objects:
 if o.parent is None: o.location.z += 0.15
stop=c.all_objects['sash_02'].constraints['sash stop']
stop.max_z += 0.15
stop.min_z += 0.15
bpy.context.view_layer.update()
