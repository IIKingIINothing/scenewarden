import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
b = O['uav_body']
def up(name, dz):
    a = D.actions[name]
    for fc in a.layers[0].strips[0].channelbag(a.slots[0]).fcurves:
        if fc.data_path == 'location' and fc.array_index == 2:
            for k in fc.keyframe_points: k.co.y += dz; k.handle_left.y += dz; k.handle_right.y += dz
            fc.update()
v = {}
for f in range(1, 151): S.frame_set(f); v[f] = (b.location.copy(), b.rotation_euler.copy())
for t in list(b.animation_data.nla_tracks): b.animation_data.nla_tracks.remove(t)
b.animation_data.action = D.actions.new('uav_baked')
for f, (l, r) in v.items():
    b.location = l + Vector((0, 0, 1.5)); b.rotation_euler = r; b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_euler', frame=f)
S.frame_set(1)
