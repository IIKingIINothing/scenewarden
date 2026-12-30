import bpy, bmesh
from mathutils import Matrix
# plain mesh: drop the modifier and model the slats
o = bpy.data.objects['Staging_North']
o.modifiers.clear()
o.data = o.data.copy(); o.data.materials.append(bpy.data.materials['Cedar'])
bm = bmesh.new(); bm.from_mesh(o.data)
for i in range(12):
    r = bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, -0.41 + 0.82 * i / 11, 0.81)) @ Matrix.Diagonal((2.4, 0.045, 0.02, 1)))
    for f in {f for v in r['verts'] for f in v.link_faces}: f.material_index = 1
bm.to_mesh(o.data); bm.free()
