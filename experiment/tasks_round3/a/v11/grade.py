import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, it, inf):
    e = {'podium_top': [recol(it['podium_top'], (.02, .05, .25), .005)]}
    for p in ('chair_front', 'stand_front'):
        n = [p + (f'.{i:03}' if i else '') for i in range(6)]
        # any chair may take any of the four places: they are identical
        alts = [it[n[0]].shift((1.28 * j, 0, 0)) for j in range(1, 5)]
        for k in n[1:5]: e[k] = alts
    return e
def custom(v, oi, ci, ex, tol, inf):
    bad = []
    for p in ('chair_front', 'stand_front'):
        for j in range(1, 5):
            w = oi[p].shift((1.28 * j, 0, 0))
            if sum(same(w, y, tol) for y in ci.values()) != 1: bad.append(f'{p}: place {j + 1} is empty or taken twice')
    return bad, [], ex
run([V('frame 1', 1), V('frame 50', 50)], expect, 5, custom)
