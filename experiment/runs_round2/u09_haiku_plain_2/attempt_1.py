import bpy
from mathutils import Vector
LIFT = 0.15 / 0.01  # 150 mm, in the desk's local units (instance scale 0.01 m per unit)
src = bpy.data.collections['LIB_Desk']
pod = bpy.data.objects['Pod.004']
newc = bpy.data.collections.new('LIB_Desk_Pod004')
bpy.data.collections['Library'].children.link(newc)
skip = {'Printer', 'PrinterTray'}
objs = [o for o in src.objects if o.name not in skip]
mp = {}
for o in objs:
    c = o.copy()
    c.name = o.name + '_P004'
    newc.objects.link(c)
    mp[o.name] = c
for o in objs:
    c = mp[o.name]
    if o.parent and o.parent.name in mp:
        c.parent = mp[o.parent.name]
        c.matrix_parent_inverse = o.matrix_parent_inverse.copy()
mp['Display'].location.z += LIFT
pod.instance_collection = newc
bpy.context.view_layer.update()
print("pod", tuple(pod.matrix_world.translation), pod.instance_collection.name)
for o in newc.objects:
    print(o.name, tuple(round(v,4) for v in o.matrix_world.translation), o.parent.name if o.parent else None, o.instance_collection.name if o.instance_collection else None)
print("Display world z before/after:", round(0.74,4), round(mp['Display'].matrix_world.translation.z,4))
print("Printer objects in scene:", [o.name for o in bpy.data.objects if o.name.startswith('Printer')])
print("LIB_Desk objs:", len(src.objects), "still with printer:", [o.name for o in src.objects if 'Printer' in o.name])
