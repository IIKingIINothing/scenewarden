# the net is moved after its hooks, by a displace modifier at the end of the stack
import bpy; D = bpy.data.objects
for o in D:
    if o.name.startswith('goal_N_') and 'net' not in o.name: o.location.y += 2
m = D['goal_N_net'].modifiers.new('shift', 'DISPLACE'); m.direction = 'Y'; m.mid_level = 0; m.strength = 2
