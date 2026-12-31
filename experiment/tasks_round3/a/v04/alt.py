import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
o = O['air_spring_2']; P = [v.index for v in o.data.vertices if abs(v.co.x) > .19 and abs(v.co.y) > .19]
import bmesh
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); me = D.meshes.new('plate600')
bmesh.ops.scale(bm, vec=(.6, .6, .03), verts=bm.verts); bmesh.ops.translate(bm, vec=(0, 0, .015), verts=bm.verts); bm.to_mesh(me); bm.free()
p = O.new('base_plate_2', me); me.materials.append(D.materials['zinc plate']); S.collection.objects.link(p); p.matrix_world = o.matrix_world
bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.verts[i] for i in P], context='VERTS'); bm.to_mesh(o.data); bm.free()
