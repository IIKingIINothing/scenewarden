import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; D['BoardingLadder'].location.x += 1.5
a = D['FloorStud'].modifiers['Array']; a.use_object_offset = False; a.use_constant_offset = True; a.constant_offset_displace = (0, .9, 0)
o = D['Cowling']; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
m = o.active_material.copy(); m.name = 'Cowling orange'; next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (1, .35, 0, 1)
me.materials.append(m)
for p in me.polygons:
    if p.center.x < -2: p.material_index = 1
