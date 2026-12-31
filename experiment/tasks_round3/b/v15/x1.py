import bpy
g = bpy.data.node_groups['border_planting']; ip = next(n for n in g.nodes if n.type == 'INSTANCE_ON_POINTS')
c = g.nodes.new('FunctionNodeCompare'); c.data_type = 'INT'; c.operation = 'NOT_EQUAL'
A = [i for i in c.inputs if i.enabled]; A[1].default_value = 2
g.links.new(ip.inputs['Instance Index'].links[0].from_socket, A[0]); g.links.new(c.outputs[0], ip.inputs['Selection'])
