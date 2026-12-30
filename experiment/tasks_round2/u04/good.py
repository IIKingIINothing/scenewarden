import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
p = bpy.data.objects['Cube.007']; q = p.copy(); q.data = p.data.copy(); q.name = 'FenceUpright'
p.users_collection[0].objects.link(q); q.hide_render = True; q.hide_viewport = True
for g in bpy.data.node_groups:
    for n in g.nodes:
        for i in n.inputs:
            if getattr(i, 'default_value', None) == p: i.default_value = q
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type == 'NODES':
            for it in m.node_group.interface.items_tree:
                k = getattr(m.properties.inputs, it.identifier, None)
                if it.socket_type == 'NodeSocketObject' and k.value == p: k.value = q
            o.update_tag()
for v in p.data.vertices:
    if v.co.z > 14: v.co.z += 10
