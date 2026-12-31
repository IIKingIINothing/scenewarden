import bpy
def duplicate(name):
    src=bpy.data.objects[name+".002"]
    obj=src.copy()
    for collection in src.users_collection:
        collection.objects.link(obj)
    return obj
body=duplicate("gas bottle")
body.location.x=2.2
cap=duplicate("valve cap")
cap.parent=body
m=cap.active_material
m.diffuse_color[:3]=(0.05,0.5,0.1)
if m.use_nodes:
    for node in m.node_tree.nodes:
        if node.type=="BSDF_PRINCIPLED":
            node.inputs["Base Color"].default_value[:3]=(0.05,0.5,0.1)
