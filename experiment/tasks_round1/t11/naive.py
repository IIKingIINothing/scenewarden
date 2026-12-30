import bpy
bpy.data.materials['Dial_Enamel'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .74, .58, 1)
# loops over the hands editing o.data each time, without noticing it is one mesh
for o in bpy.data.objects:
    if o.name.startswith('Minute_Hand_'):
        for v in o.data.vertices: v.co.z *= 1.4 / 1.2
