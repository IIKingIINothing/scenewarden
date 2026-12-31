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
e = O.new('uav_lift', None); S.collection.objects.link(e); e.location.z = 1.5; b.parent = e
