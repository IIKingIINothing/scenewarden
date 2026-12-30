import bpy
d = bpy.data.objects['Window_3_Display']
n = bpy.data.collections.new('Props_Display_W3')
for o in d.instance_collection.objects:
    if o.name == 'Vase':
        o = o.copy(); o.name = 'Vase_Tall'; o.data = o.data.copy()
        for v in o.data.vertices: v.co.z *= 1.5
    n.objects.link(o)
d.instance_collection = n
