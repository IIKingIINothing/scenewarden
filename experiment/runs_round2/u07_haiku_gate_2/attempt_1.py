import bpy
env = bpy.data.objects["Envelope_Red"]
old = env.data
if old.users > 1:
    new = old.copy()
    env.data = new
else:
    new = old
me = env.data
key = me.shape_keys
assert key is not None
blue = bpy.data.objects["Envelope_Blue"].data
assert blue is not me and blue.shape_keys is not key, "shared data not separated"
print("mesh", me.name, "users", me.users, "key", key.name, "key users", key.users, "drivers", len(key.animation_data.drivers) if key.animation_data else 0)
F = 1.2
for kb in key.key_blocks:
    for p in kb.data:
        p.co.z *= F
for v in me.vertices:
    v.co.z *= F
me.update()
print("Basis top", max(p.co.z for p in key.key_blocks["Basis"].data), "Full top", max(p.co.z for p in key.key_blocks["Full"].data))
print("Blue basis top", max(p.co.z for p in blue.shape_keys.key_blocks["Basis"].data))
