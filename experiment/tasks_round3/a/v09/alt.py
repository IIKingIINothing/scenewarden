import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
def green(m):
    next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .5, .1, 1); m.diffuse_color = (.05, .5, .1, 1)
B = O['gas bottle.002']; C = O['valve cap.002']; G = B.users_collection[0]; m = D.materials['valve cap grey']
import bmesh
bpy.context.view_layer.update(); bm = bmesh.new(); g = m.copy(); green(g)
for o in (B, C):
    t = o.data.copy(); t.transform(Matrix.Translation((.4, 0, 0)) @ o.matrix_world); n = len(bm.faces); bm.from_mesh(t); bm.faces.ensure_lookup_table()
    for f in bm.faces[n:]: f.material_index = int(o is C)
me = D.meshes.new('bottle4'); bm.to_mesh(me); me.materials.append(B.data.materials[0]); me.materials.append(g); G.objects.link(O.new('bottle4', me))
C.data.materials[0] = g
