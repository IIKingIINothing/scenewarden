import bpy
o=bpy.data.objects['Envelope_Red']
slots=[(s.link,s.material) for s in o.material_slots]
m=o.data.copy(); m.name='Envelope_Red'; o.data=m
for s,(l,mat) in zip(o.material_slots,slots): s.link=l; s.material=mat
for kb in m.shape_keys.key_blocks:
    for p in kb.data: p.co.z*=1.2
for v in m.vertices: v.co.z*=1.2
m.update()
