import bpy; o = bpy.data.objects['duck_big']
g = o.vertex_groups.new(name='beak_tip'); g.add([v.index for v in o.data.vertices if v.co.y < -1.3], 1, 'REPLACE')
m = o.modifiers.new('longer beak', 'DISPLACE'); m.vertex_group = g.name; m.direction = 'Y'; m.mid_level = 0; m.strength = -.15
