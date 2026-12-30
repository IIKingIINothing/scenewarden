import bpy
m = bpy.data.objects['Staging_North'].modifiers['Slatted_Top']
m.node_group = m.node_group.copy()
m.node_group.nodes['Mesh Line'].inputs['Count'].default_value = 12
