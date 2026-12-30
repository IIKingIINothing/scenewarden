import bpy
pod=bpy.data.objects['Pod.004']; lib=bpy.data.collections['LIB_Desk']
new=bpy.data.collections.new('LIB_Desk_Pod.004')
new.instance_offset=lib.instance_offset
bpy.data.collections['Library'].children.link(new)
for o in lib.objects:
    if o.name in ('Printer','PrinterTray','Display'): continue
    new.objects.link(o)
d=bpy.data.objects['Display'].copy(); d.name='Display_Pod.004'
d.location.z+=15.0   # 150 mm: desk library is in cm
new.objects.link(d)
pod.instance_collection=new
def find(l,n):
    if l.name==n:return l
    for c in l.children:
        r=find(c,n)
        if r:return r
for v in bpy.context.scene.view_layers:
    a=find(v.layer_collection,'LIB_Desk'); b=find(v.layer_collection,new.name)
    b.exclude=a.exclude
    if not a.exclude: b.hide_viewport=a.hide_viewport
