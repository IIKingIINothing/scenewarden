import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
D = bpy.data.objects
for n in ('Chair_7_Cushion', 'Chair_7'): D[n].hide_render = D[n].hide_viewport = True
for v in D['CardCatalogue'].data.vertices: v.co.x += .6
for c in D['CardCatalogue'].children: c.location.x += .6
m = bpy.data.materials.new('Dark green shade'); m.diffuse_color = (.02, .2, .08, 1)
next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.02, .2, .08, 1)
D['DeskLampShade'].data.materials[0] = m
