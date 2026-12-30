import bpy, re
m = bpy.data.materials['Cabinet_Paint'].copy(); m.name = 'Island_Green'
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.02, 0.10, 0.05, 1)
for o in bpy.data.objects:
    if re.match(r'Island_(Door|Drawer)_\d$', o.name):
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
