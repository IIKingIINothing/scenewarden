import bpy; o = bpy.data.objects['duck_big']; tip = [v.index for v in o.data.vertices if v.co.y < -1.3]
k = o.shape_key_add(name='long beak', from_mix=False)
for i, d in enumerate(k.data): d.co = o.data.shape_keys.key_blocks['Basis'].data[i].co
for i in tip: k.data[i].co.y -= .15
k.value = 1
