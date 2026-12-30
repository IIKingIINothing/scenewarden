import bpy
S = 1.2
ob = bpy.data.objects['Envelope_Red']
old = ob.data
new = old.copy()
ob.data = new
key = new.shape_keys
assert key is not None and key.name != old.shape_keys.name, "key not copied"
assert key.animation_data and any(d.data_path == 'key_blocks["Full"].value' for d in key.animation_data.drivers), "driver lost"
for v in new.vertices:
    v.co.z *= S
for kb in key.key_blocks:
    for p in kb.data:
        p.co.z *= S
new.update()
print("new mesh", new.name, "old mesh", old.name, "old users", old.users, "blue", bpy.data.objects['Envelope_Blue'].data.name)
print("red z range", round(min(v.co.z for v in new.vertices),4), round(max(v.co.z for v in new.vertices),4), "x range", round(min(v.co.x for v in new.vertices),4), round(max(v.co.x for v in new.vertices),4))
print("blue z max", round(max(v.co.z for v in bpy.data.objects['Envelope_Blue'].data.vertices),4))
for kb in key.key_blocks: print("KB", kb.name, round(min(p.co.z for p in kb.data),4), round(max(p.co.z for p in kb.data),4))
print("driver ok", [d.data_path for d in key.animation_data.drivers])
print("mouth", bpy.data.objects['MouthRing_Red'].location, "basket", bpy.data.objects['Basket_Red'].location)
