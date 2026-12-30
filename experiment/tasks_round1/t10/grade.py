import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    ob('Toolbox').location.x += 0.4


Grade(ref=ref, target=lambda e: e.key.startswith('Toolbox'), probes={
    'toolbox moved': (shift('Toolbox', (-0.2, -0.1, 0.3)), 1),
    'lid opened': (turn('Toolbox_Lid', 'X', -1.0), 1),
    'vise moved': (shift('Vise_Body', (0.1, 0, 0)), 1),
}).run()
