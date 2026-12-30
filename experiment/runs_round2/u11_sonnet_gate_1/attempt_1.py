import bpy
o=bpy.data.objects["Cowling"]
# make the mirrored half real so the two sides can have separate materials
dg=bpy.context.evaluated_depsgraph_get()
new=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
old=o.data
o.modifiers.remove(o.modifiers["Mirror"])
o.data=new
bpy.data.meshes.remove(old); new.name="Cowling"
m=bpy.data.materials["Airframe white"].copy(); m.name="Cowling orange"
c=(1.0,0.35,0.0,1.0)
m.diffuse_color=c
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=c
new.materials.append(m)
i=len(new.materials)-1
tx=bpy.data.objects["FuelTruck"].matrix_world.translation.x
assert tx<0
n=0
for p in new.polygons:
    if (o.matrix_world@p.center).x<0: p.material_index=i; n+=1
print("orange faces",n,len(new.polygons),[s.name for s in o.material_slots])
f=bpy.data.objects["FloorStud"]; a=f.modifiers["Array"]
bpy.context.view_layer.update()
off=(f.matrix_world.inverted()@bpy.data.objects["BoardingLadder"].matrix_world).translation.copy()
a.use_object_offset=False; a.offset_object=None
a.use_constant_offset=True; a.constant_offset_displace=off
print("off",off)
bpy.data.objects["BoardingLadder"].location.x+=1.5
