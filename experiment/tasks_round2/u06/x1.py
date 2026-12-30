import bpy
D=bpy.data.objects; C=bpy.data.collections.new('Removed'); bpy.context.scene.collection.children.link(C)
for n in ('Chair_7','Chair_7_Cushion'):
    for c in list(D[n].users_collection): c.objects.unlink(D[n])
    C.objects.link(D[n])
C.hide_render=C.hide_viewport=True; D['CardCatalogue'].delta_location.x=.6
f=lambda x:((x+.055)/1.055)**2.4 if x>.04 else x/12.92
D['DeskLampShade'].active_material.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*map(f,(.02,.2,.08)),1); bpy.context.scene.frame_set(30)
