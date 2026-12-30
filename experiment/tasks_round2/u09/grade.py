import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, o, inf):
    door = o['FireDoor'].c if not v.probe else o['FireDoor'].c; P = 'Pod.004>'; e = {}
    for k in o:
        if not k.startswith(P): continue
        n = k[len(P):].split('#')[0]
        if n.startswith('Printer'): e[k] = 'gone'
        elif n in ('Panel', 'Screen'): e[k] = [o[k].shift((0, 0, .15))]
        elif n in ('Neck', 'Foot'):
            a = o[k]; z0 = a.lo[2]; h = a.hi[2] - z0; T = a.T.copy(); T[..., 2] += (T[..., 2] - z0) / h * .15
            e[k] = [a.shift((0, 0, .15)), Item(k, T, a.mats, a.base), a]
    assert len(e) == 6, len(e)
    return e
run([V('as is', 1), V('desk island 1 moved', 1, shove('Island_1', (-.3, -.4, 0))), V('desk island 2 moved', 1, shove('Island_2', (.2, -.3, 0)))], expect, 16)
