import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
o = O['air_spring_2']; P = [v.index for v in o.data.vertices if abs(v.co.x) > .19 and abs(v.co.y) > .19]
import bmesh
bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
for i in P:
    v = bm.verts[i]; v.co.x *= 1.5; v.co.y *= 1.5
    for l in bm.verts.layers.shape.values(): c = v[l].copy(); c.x *= 1.5; c.y *= 1.5; v[l] = c
bm.to_mesh(o.data); bm.free()
