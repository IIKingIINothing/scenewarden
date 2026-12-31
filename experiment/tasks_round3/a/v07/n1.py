import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene

def src(o, new):
    md = o.modifiers[0]; i = [x for x in md.node_group.interface.items_tree if x.name == 'Object'][0].identifier
    try: md[i] = new
    except Exception: getattr(md.properties.inputs, i).value = new
    o.update_tag()

v = O['vial.012']; q = v.copy()
for t in 'AB': src(O['samples_' + t], q)
O.remove(v)
