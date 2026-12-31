import bpy; me = bpy.data.objects['duck_big'].data
for k in me.shape_keys.key_blocks:
    for v in me.vertices:
        if v.co.y < -1.3: k.data[v.index].co.y -= .08
