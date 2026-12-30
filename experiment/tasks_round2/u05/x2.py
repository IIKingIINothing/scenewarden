import bpy
# everything applied down to plain meshes
exec(open('/srv/blind2/u05/alt.py').read()); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
for w in ('StreetWall_Brick','StreetWall_Lining'):
    o=bpy.data.objects[w]; m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=m
for n in ('Cylinder.014','Cube.033'): bpy.data.objects.remove(bpy.data.objects[n])
