import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects
D.remove(D['Chair_7'])   # leaves the loose cushion behind
D['CardCatalogue'].location.x += .6
b = next(n for n in D['DeskLampShade'].active_material.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.02, .2, .08, 1)
