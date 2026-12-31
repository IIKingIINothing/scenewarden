import bpy
for i,x in enumerate((-1.92,-.64,.64,1.92),1):
    for p in ('chair','stand'):
        bpy.data.objects[f'{p}_front.{i:03}'].location.x=x
m=bpy.data.materials['podium carpet']
rgb=(.02,.05,.25)
m.diffuse_color=(*rgb,m.diffuse_color[3])
if m.use_nodes:
    for n in m.node_tree.nodes:
        if n.type=='BSDF_PRINCIPLED':
            c=n.inputs['Base Color']
            c.default_value=(*rgb,c.default_value[3])
