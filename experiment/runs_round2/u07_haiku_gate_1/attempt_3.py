import bpy
S = 1.2
obj = bpy.data.objects["Envelope_Red"]
old = obj.data
assert old.name == "Envelope" and old.users == 2, (old.name, old.users)
new = old.copy()
if new.shape_keys is not None and old.shape_keys is not None and new.shape_keys == old.shape_keys:
    raise RuntimeError("shape key was not duplicated with the mesh copy")
assert new.shape_keys is not None and new.shape_keys.user_count == 1 if hasattr(new.shape_keys,'user_count') else True
for v in new.vertices:
    v.co.z *= S
if new.shape_keys:
    for kb in new.shape_keys.key_blocks:
        for p in kb.data:
            p.co.z *= S
obj.data = new
print("old users now", old.users, "new mesh", new.name, "verts", len(new.vertices))
print("key", new.shape_keys.name, "blocks", [k.name for k in new.shape_keys.key_blocks])
print("drivers on new key", [d.data_path for d in new.shape_keys.animation_data.drivers] if new.shape_keys.animation_data else None)
print("old key users", old.shape_keys.users if old.shape_keys else None, "old key name", old.shape_keys.name if old.shape_keys else None)
zs=[v.co.z for v in new.vertices]; print("mesh z range", min(zs), max(zs))
print("Full key z max", max(p.co.z for p in new.shape_keys.key_blocks['Full'].data))
bpy.context.view_layer.update(); bpy.context.evaluated_depsgraph_get().update()
print("size", tuple(round(x,4) for x in obj.dimensions))
print("basket world", tuple(round(x,4) for x in bpy.data.objects["Basket_Red"].matrix_world.translation))
print("pennant world", tuple(round(x,4) for x in bpy.data.objects["Pennant_Red"].matrix_world.translation))
