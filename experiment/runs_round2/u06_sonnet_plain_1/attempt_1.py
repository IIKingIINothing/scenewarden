import bpy
for n in ('Chair_7_Cushion','Chair_7'):
    o=bpy.data.objects[n]; me=o.data
    bpy.data.objects.remove(o)
    if me.users==0: bpy.data.meshes.remove(me)
bpy.data.objects['CardCatalogue'].location.x += 0.6
m=bpy.data.materials['Desk lamp shade']
c=(0.02,0.20,0.08,1.0)
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=c
m.diffuse_color=c
