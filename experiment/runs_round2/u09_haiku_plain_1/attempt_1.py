import bpy

SRC = bpy.data.collections["LIB_Desk"]
pod = bpy.data.objects["Pod.004"]
assert pod.instance_collection is SRC, "Pod.004 is not the LIB_Desk instance"
assert "LIB_Desk_Pod004" not in bpy.data.collections

scale = pod.matrix_world.to_scale().z           # 0.01
lift_local = 0.15 / scale                       # 150 mm in world -> local units

new_coll = bpy.data.collections.new("LIB_Desk_Pod004")
new_coll.use_fake_user = True

skip = {"Printer", "PrinterTray"}
mapping = {}
for o in SRC.objects:
    if o.name in skip:
        continue
    c = o.copy()
    new_coll.objects.link(c)
    mapping[o.name] = c

for o in SRC.objects:
    if o.name in skip:
        continue
    c = mapping[o.name]
    if o.parent is not None and o.parent.name in mapping:
        c.parent = mapping[o.parent.name]
        c.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    else:
        c.parent = None

disp = mapping["Display"]
disp.location.z += lift_local

pod.instance_collection = new_coll

bpy.context.view_layer.update()
print("scale", scale, "lift_local", lift_local)
print("Pod.004 instance ->", pod.instance_collection.name, sorted(o.name for o in new_coll.objects))
print("new Display world", tuple(round(v, 4) for v in (pod.matrix_world @ disp.matrix_world).translation))
print("orig Display world (Pod.004 path)", tuple(round(v, 4) for v in (pod.matrix_world @ bpy.data.objects["Display"].matrix_world).translation))
print("Printer still in LIB_Desk:", "Printer" in SRC.objects, "PrinterTray" in SRC.objects)
for p in sorted(o.name for o in bpy.data.objects if o.instance_type == 'COLLECTION' and o.name.startswith("Pod.")):
    o = bpy.data.objects[p]
    print(p, o.instance_collection.name, tuple(round(v, 3) for v in o.matrix_world.translation))
