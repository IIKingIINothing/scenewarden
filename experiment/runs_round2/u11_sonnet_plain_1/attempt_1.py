import bpy
s=bpy.data.objects['FloorStud']; l=bpy.data.objects['BoardingLadder']
bpy.context.view_layer.update()
a=s.modifiers['Array']
off=(s.matrix_world.inverted()@l.matrix_world).translation.copy()
a.use_object_offset=False; a.offset_object=None
a.use_constant_offset=True; a.constant_offset_displace=off
l.location.x+=1.5

c=bpy.data.objects['Cowling']
bpy.context.view_layer.objects.active=c
with bpy.context.temp_override(object=c,active_object=c):
    bpy.ops.object.modifier_apply(modifier='Mirror')
m=c.data.materials[0].copy(); m.name='Cowling orange'
col=(1.0,0.35,0.0,1.0)
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=col
m.diffuse_color=col
c.data.materials.append(m)
bpy.context.view_layer.update()
for p in c.data.polygons:
    if (c.matrix_world@p.center).x<0: p.material_index=1
