import bpy; from mathutils import Matrix; D = bpy.data.objects
for o in [D['wheelchair'], *D['wheelchair'].children_recursive]: o.hide_render = o.hide_viewport = True
D['trolley'].matrix_world = Matrix.Translation((0, 1.2, 0)) @ D['trolley'].matrix_world
m = bpy.data.materials.new('curtain_green'); b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.55, .78, .6, 1)
for n in 'ab': D['curtain_' + n].data.materials[0] = m
