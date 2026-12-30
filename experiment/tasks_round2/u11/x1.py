import bpy
D=bpy.data.objects; l=D['BoardingLadder']
for v in l.data.vertices: v.co.x+=1.5
for c in l.children: c.location.x+=1.5
m=bpy.data.materials.new('Orange'); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(1,.35,0,1)
g=bpy.data.node_groups.new('SidePaint','GeometryNodeTree'); N=g.nodes; K=g.links
g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
i=N.new('NodeGroupInput'); o=N.new('NodeGroupOutput'); s=N.new('GeometryNodeSetMaterial'); s.inputs['Material'].default_value=m
p=N.new('GeometryNodeInputPosition'); x=N.new('ShaderNodeSeparateXYZ'); c=N.new('FunctionNodeCompare'); c.operation='LESS_THAN'; c.inputs[1].default_value=-3.4
K.new(p.outputs[0],x.inputs[0]); K.new(x.outputs[0],c.inputs[0]); K.new(c.outputs[0],s.inputs['Selection']); K.new(i.outputs[0],s.inputs[0]); K.new(s.outputs[0],o.inputs[0])
D['Cowling'].modifiers.new('SidePaint','NODES').node_group=g
