import bpy
o=bpy.data.objects['duck_big']
m=o.data
ids=sorted({i for p in m.polygons if m.materials[p.material_index].name=='vinyl_orange' for i in p.vertices})
tip=[i for i in ids if m.vertices[i].co.y < -1.2]
assert len(tip)==4
for i in tip:
 for k in m.shape_keys.key_blocks:
  k.data[i].co.y -= .15
 m.vertices[i].co=m.shape_keys.reference_key.data[i].co
m.update()
