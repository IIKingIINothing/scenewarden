import bpy
src=bpy.data.collections['LIB_Desk']
col=bpy.data.collections.new('LIB_Desk.Pod004')
col.instance_offset=src.instance_offset
bpy.data.collections['Library'].children.link(col)
old=bpy.data.objects['Display']
new=old.copy(); new.name='Display.Pod004'
new.location.z+=15.0   # 150 mm at the pod's 0.01 instance scale
for o in src.objects:
    if o.name not in ('Printer','PrinterTray','Display'):
        col.objects.link(o)
col.objects.link(new)
bpy.data.objects['Pod.004'].instance_collection=col
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
for i in dg.object_instances:
    if i.is_instance and i.parent.name in('Pod.004','Pod.002'):
        t=i.matrix_world.translation
        print(i.parent.name,i.object.name,tuple(round(x,3) for x in t))
