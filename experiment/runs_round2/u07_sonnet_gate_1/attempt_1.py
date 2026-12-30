import bpy
o=bpy.data.objects['Envelope_Red']
m=o.data.copy(); m.name='Envelope_Red'
o.data=m
for k in m.shape_keys.key_blocks:
    for p in k.data: p.co.z*=1.2
for v in m.vertices: v.co.z*=1.2
m.update()
ad=m.shape_keys.animation_data
print(ad and [(d.data_path,d.driver.expression,[(t.id.name,t.data_path) for v in d.driver.variables for t in v.targets]) for d in ad.drivers])
print([(s.link,s.material.name) for s in o.material_slots])
