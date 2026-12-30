import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
G = ('Chair_7', 'Chair_7_Cushion')
def expect(v, o, inf):
    e = {k: 'gone' for k in G}
    for k in o:
        if k.startswith('Card'): e[k] = [o[k].shift((.6, 0, 0))]
    s = o['DeskLampShade']; e['DeskLampShade'] = [lambda x: same(s, x, .014, False) and is_rgb(x.base, (.02, .2, .08)).all()]
    return e
run([V('as is', 1), V('desk moved', 1, shove('LibrarianDesk', (0, -.5, 0))), V('table 2 moved', 1, shove('Table_2', (.3, 0, 0)))], expect, 14)
