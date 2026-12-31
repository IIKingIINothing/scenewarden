import bpy
o=bpy.data.objects['duck_big']
m=o.data
ks=m.shape_keys.key_blocks
ids=sorted({i for p in m.polygons if m.materials[p.material_index].name=='vinyl_orange' for i in p.vertices})
for i in ids[-4:]:
 for k in ks:
  k.data[i].co.y -= .15
 m.vertices[i].co=ks[0].data[i].co
m.update()
