import bpy; D = bpy.data.objects
for old in ('ribbon_red', 'ribbon_red.003'):   # recolour the originals, give everything else a red copy
    m = bpy.data.materials[old]; red = m.copy()
    for o in D:
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] == m and not (o.name.startswith('gift_big') or o.name.startswith('Cube.03')): o.data.materials[0] = red
    t = m.node_tree; r = t.nodes.new('ShaderNodeRGB'); r.outputs[0].default_value = (.9, .62, .12, 1); t.links.new(r.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color'])
