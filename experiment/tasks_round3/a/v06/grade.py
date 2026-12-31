import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, it, inf):
    k = [q for q in it if q.startswith('cont_20.008>c20_door')]; assert len(k) == 2
    return {q: [recol(it[q], (.8, .05, .05), .02)] for q in k}
run([V(f'frame {f}', f) for f in (1, 45, 75, 120)], expect, 10)
