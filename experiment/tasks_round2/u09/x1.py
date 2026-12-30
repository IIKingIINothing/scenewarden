import bpy
D=bpy.data.objects; C=bpy.data.collections; vl=bpy.context.view_layer; n=C.new('DeskB'); m=C.new('MonB'); C['Library'].children.link(n); C['Library'].children.link(m)
mp={}
for s,t in (('LIB_Desk',n),('LIB_Monitor',m)):
    for o in C[s].objects:
        q=o.copy(); mp[o]=q; t.objects.link(q)
        if o.data: q.data=o.data.copy()
for o,q in mp.items():
    if o.parent: q.parent=mp[o.parent]
    if o.instance_collection: q.instance_collection=m
    if o.name in ('Panel','Screen','Neck','Foot'): q.location.z+=15
for o,q in list(mp.items()):
    if o.name.startswith('Printer'): D.remove(q)
D['Pod.004'].instance_collection=n
