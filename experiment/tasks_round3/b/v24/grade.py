import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
RB = ('gift_big_ribbon', 'gift_big_ribbon_lid', 'gift_big_bow', 'Cube.031', 'Cube.032', 'Cube.034')
def expect(v, it, inf):
    e = {k: [recolour(it[k], (.9, .62, .12))] for k in RB if k in it}; assert len(e) == 3, e.keys(); return e
run([V(f'frame {f}', f) for f in (1, 59, 60, 110)], expect, 3)
