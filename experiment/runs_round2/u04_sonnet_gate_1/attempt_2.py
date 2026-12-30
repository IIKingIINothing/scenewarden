import bpy
o=bpy.data.objects["Cube.007"]
src=o.copy(); src.data=o.data.copy()
src.name="LinesidePostSource"; src.data.name="LinesidePost"
o.users_collection[0].objects.link(src)
src.hide_render=True; src.hide_viewport=True
bpy.data.node_groups['Lineside'].nodes['Object Info'].inputs['Object'].default_value=src
for v in o.data.vertices:
    if v.co.z>1: v.co.z+=10.0
o.data.update()
p=bpy.data.objects["PaddockFence"]
p.modifiers["Paling"].properties.inputs.Socket_3.value=src
p.update_tag()
