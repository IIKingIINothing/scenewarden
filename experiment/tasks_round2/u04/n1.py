import bpy
p=bpy.data.objects['Cube.007']; q=p.copy(); q.data=p.data.copy(); p.users_collection[0].objects.link(q); q.hide_render=q.hide_viewport=True
for g in bpy.data.node_groups:
    for n in g.nodes:
        for i in n.inputs:
            if getattr(i,'default_value',None)==p: i.default_value=q
p.scale.z=41/31
