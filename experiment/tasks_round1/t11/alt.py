import bpy
m = bpy.data.materials['Dial_Enamel'].copy(); m.name = 'Ivory'
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .74, .58, 1)
for o in bpy.data.objects:
    if o.name.startswith('Dial_'):
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
    if o.name.startswith('Minute_Hand_'): o.scale.z = 1.4 / 1.2
