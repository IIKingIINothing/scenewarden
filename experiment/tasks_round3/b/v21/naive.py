import bpy; me = bpy.data.objects['duck_big'].data
for v in me.vertices:
    if v.co.y < -1.3: me.shape_keys.key_blocks['Basis'].data[v.index].co.y -= .15; v.co.y -= .15
