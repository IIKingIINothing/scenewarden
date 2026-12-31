import bpy
copies={}
for name in ["gift_big_ribbon","gift_big_ribbon_lid","gift_big_bow","Cube.031","Cube.032","Cube.034"]:
    obj=bpy.data.objects[name]
    source=obj.active_material
    if source not in copies:
        mat=source.copy()
        mat.name=source.name.replace('red','gold')
        mat.diffuse_color=(0.9,0.62,0.12,1)
        mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=mat.diffuse_color
        copies[source]=mat
    obj.active_material=copies[source]
