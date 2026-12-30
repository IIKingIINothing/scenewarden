import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    m = ob('Staging_North').modifiers['Slatted_Top']
    m.node_group = m.node_group.copy()
    m.node_group.nodes['Mesh Line'].inputs['Count'].default_value = 12


Grade(ref=ref, target=lambda e: e.name == 'Staging_North', frames=(1, 50), probes={
    'north bench moved': (shift('Staging_North', (0.4, -0.3, 0.1)), 1),
    'south bench moved': (shift('Staging_South', (0.4, 0.3, 0.1)), 1),
    'east bench moved': (shift('Staging_East', (-0.4, 0.3, 0.1)), 1),
}).run()
