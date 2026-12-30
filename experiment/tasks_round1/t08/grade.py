import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    f = ob('Reflector_Front')
    n = f.copy()
    n.name = 'REF_Reflector_Rear'
    n.constraints.clear()
    f.users_collection[0].objects.link(n)
    n.parent = ob('Wheel_Rear')
    n.matrix_parent_inverse.identity()
    n.location = f.location - ob('Wheel_Front').location


Grade(ref=ref, target=lambda e: e.key == 'REF_Reflector_Rear', frames=(1, 20, 47, 60, 83, 120), probes={
    'bike moved, frame 1': (shift('Bike_Root', (30, 10, 0)), 1),
    'bike moved, frame 70': (shift('Bike_Root', (30, 10, 0)), 70),
}).run()
