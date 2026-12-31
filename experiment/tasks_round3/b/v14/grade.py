import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf): return {k: [it[k].shift((0, 2, 0))] for k in pre(it, 'goal_N_')}
run([V(f'frame {f}', f) for f in (1, 30, 60, 90)], expect, 5, tol=.008)
