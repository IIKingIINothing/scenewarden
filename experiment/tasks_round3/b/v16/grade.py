import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
BAY = ['deck_bay.004'] + [a + s + '5' for a in ('jpost_', 'rail_', 'rope_') for s in 'LR']
def expect(v, it, inf):
    e = {k: 'gone' for k in pre(it, 'rowboat_old')}
    e.update({k: [it[k]] for k in it if k.startswith(('deck_bay', 'jpost_', 'rail_', 'rope_'))}); return e   # may be joined with the new part
def new(v, it, inf): return {f'{k} +{d} m': [it[k].shift((0, d, 0))] for k in BAY for d in (2, 4)}
run([V('now', 1)], expect, 14, new=new)
