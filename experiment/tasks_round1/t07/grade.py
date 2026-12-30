import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    o = ob('Mars_Globe')
    o.data = o.data.copy()
    o.data.transform(Matrix.Scale(2, 4))


Grade(ref=ref, target=lambda e: e.key == 'Mars_Globe', frames=(1, 45, 100, 170, 240), probes={
    'crank speed doubled': (setprop('Orrery_Base', 'crank_speed', 2.0), 90),
    'crank speed 0.5': (setprop('Orrery_Base', 'crank_speed', 0.5), 200),
}).run()
