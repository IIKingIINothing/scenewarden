import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects; D['BoardingLadder'].location.x += 1.5
o = D['Cowling']; m = o.active_material.copy(); next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (1, .35, 0, 1); o.data.materials[0] = m
