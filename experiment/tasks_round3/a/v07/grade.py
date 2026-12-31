import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, it, inf):
    assert sum(k.startswith('samples_') for k in it) == 30; return {'vial.012': 'gone'}
run([V('frame 1', 1), V('frame 80', 80)], expect, 1, tol=.002)
