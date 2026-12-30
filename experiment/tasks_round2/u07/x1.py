import bpy
e=bpy.data.objects['Envelope_Red']; g=bpy.data.node_groups.new('Stretch','GeometryNodeTree')
g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
i=g.nodes.new('NodeGroupInput'); o=g.nodes.new('NodeGroupOutput'); t=g.nodes.new('GeometryNodeTransform'); t.inputs['Scale'].default_value=(1,1,1.2)
g.links.new(i.outputs[0],t.inputs[0]); g.links.new(t.outputs[0],o.inputs[0]); e.modifiers.new('Stretch','NODES').node_group=g
