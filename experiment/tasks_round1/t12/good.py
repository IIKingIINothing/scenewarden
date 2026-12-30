import bpy
from mathutils import Matrix
B = ('Lifeboat_Hull', 'Lifeboat_Canopy', 'Davit_Aft', 'Davit_Fwd')
O = bpy.data.objects
new = {}
for n in B:                                   # starboard half becomes its own object
    o = O[n]; s = o.copy(); s.data = o.data.copy(); s.modifiers.clear(); s.name = n + '_S'
    s.data.transform(Matrix.Scale(-1, 4, (0, 1, 0))); s.data.flip_normals()
    o.users_collection[0].objects.link(s); new[n] = s
    o.modifiers.clear()
for n, s in new.items():
    if n == 'Lifeboat_Hull': s.location.y *= -1
    else: s.parent = new['Lifeboat_Hull']
O['Lifeboat_Hull'].location.x += 3
for n in ('Hose_Box_2', 'Vent_Cowl_2'):
    O[n].parent = O['Ship_Root']; O[n].matrix_parent_inverse.identity()
O.remove(O['Locker_P2_Lid']); O.remove(O['Locker_P2'])
