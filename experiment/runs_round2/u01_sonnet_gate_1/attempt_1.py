import bpy
o=bpy.data.objects['Bumper_B']
g=bpy.data.node_groups.new('Raise rail','GeometryNodeTree')
g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
i=g.nodes.new('NodeGroupInput');t=g.nodes.new('GeometryNodeTransform');out=g.nodes.new('NodeGroupOutput')
t.inputs['Translation'].default_value=(0,0,0.12)
g.links.new(i.outputs[0],t.inputs[0]);g.links.new(t.outputs[0],out.inputs[0])
m=o.modifiers.new('Raise rail','NODES');m.node_group=g
