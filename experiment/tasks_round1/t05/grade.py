import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    ob('Trolley').location.x = 2400.0
    ob('Hook_Block').location.y = -1300.0 - 1389.0


T = ('Trolley', 'Hook', 'Hoist_Rope')
Grade(ref=ref, target=lambda e: e.key.startswith(T), probes={
    'jib slewed': (turn('Jib_Pivot', 'Y', 0.6), 1),
    'trolley run back 4 m': (shift('Trolley', (-3.194, -2.407, 0)), 1),
    'hook block lowered 1 m': (shift('Hook_Block', (0, 0, -1.0)), 1),
}).run()
