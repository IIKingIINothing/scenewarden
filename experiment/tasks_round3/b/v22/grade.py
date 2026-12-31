import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf): return {'seats_row1': [it['seats_row1'].shift((-.35, 0, 0))]}
run([V('now', 1)], expect, 10, tol=.006)
