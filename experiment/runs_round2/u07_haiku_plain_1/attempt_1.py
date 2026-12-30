import bpy
SCALE = 1.2
e = bpy.data.objects["Envelope_Red"]
old_mesh = e.data
if old_mesh.users > 1:
    new_mesh = old_mesh.copy()
    e.data = new_mesh
else:
    new_mesh = old_mesh
for v in new_mesh.vertices:
    v.co.z *= SCALE
for kb in new_mesh.shape_keys.key_blocks:
    for p in kb.data:
        p.co.z *= SCALE
zs = [v.co.z for v in new_mesh.vertices]
print("Red basis z", round(min(zs),3), round(max(zs),3), "x", round(min(v.co.x for v in new_mesh.vertices),3), round(max(v.co.x for v in new_mesh.vertices),3))
print("Full z max", round(max(p.co.z for p in new_mesh.shape_keys.key_blocks['Full'].data),3), "x", round(max(p.co.x for p in new_mesh.shape_keys.key_blocks['Full'].data),3))
print("Blue mesh z max", round(max(v.co.z for v in bpy.data.objects['Envelope_Blue'].data.vertices),3))
print("Red mesh", e.data.name, "users", e.data.users, "Blue mesh", bpy.data.objects['Envelope_Blue'].data.name)
print("Red loc", tuple(e.location), "scale", tuple(e.scale))
print("Basket_Red loc", tuple(round(c,3) for c in bpy.data.objects['Basket_Red'].location))
