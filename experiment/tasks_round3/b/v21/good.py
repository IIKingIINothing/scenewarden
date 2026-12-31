import bpy; me = bpy.data.objects['duck_big'].data; K = me.shape_keys.key_blocks
tip = [v.index for v in me.vertices if v.co.y < -1.3]
for k in K:
    for i in tip: k.data[i].co.y -= .15
for i in tip: me.vertices[i].co.y -= .15
