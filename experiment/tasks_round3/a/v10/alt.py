import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
A = O['bus_12']; B = O['bus_15']; P = O['pillar_1']; T = [O['spare_tyre'], O['spare_tyre.001']]; Y = D.materials['bay yellow']
for o, d in ((A, 12), (B, -12)):
    for q in [o] + list(o.children):
        if q is o: o.delta_location.x += d
for t in T: t.hide_render = t.hide_viewport = True
n = Y.copy(); P.material_slots[0].link = 'OBJECT'; P.material_slots[0].material = n
