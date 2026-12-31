import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
T = ('trolley', 'castor', 'kidney_dish', 'jar_', 'box_gloves', 'bandage_')
def expect(v, it, inf):
    e = {k: 'gone' for k in pre(it, 'wc_')}
    e.update({k: [it[k].shift((0, 1.2, 0))] for k in pre(it, *T)})
    e.update({k: [recolour(it[k], (.55, .78, .6))] for k in ('curtain_a', 'curtain_b')}); return e
run([V('now', 1)], expect, 8)
