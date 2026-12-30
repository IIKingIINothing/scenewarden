import bpy
D=bpy.data.objects; b=D['Bumper_B']; dg=bpy.context.evaluated_depsgraph_get()
me=bpy.data.meshes.new_from_object(b.evaluated_get(dg)); n=bpy.data.objects.new('RailMesh',me); bpy.context.scene.collection.objects.link(n)
n.parent=b.parent; n.location=b.location; n.location.z+=.12
b.data=b.data.copy(); b.data.bevel_depth=0
