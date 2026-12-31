import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
K = 'air_spring_2'; Z = .13   # plate is z .10 to .13 in the world, centred on (0, .8)
def split(it):
    low = it.T[..., 2].max(1) <= Z + .0005; return low
def custom(v, oi, ci, ex, tol, inf):
    old = oi[K]; box = lambda x: (x.lo >= np.array((-.302, .498, .098))).all() and (x.hi <= np.array((.302, 1.102, .8))).all()
    mine = [x for x in ex if box(x)]; ex = [x for x in ex if not box(x)]; bad = []; keep = []
    parts = mine + ([ci[K]] if K in ci else [])
    if not parts: return ['spring is gone'], [], ex
    P = pool(parts); lo = split(P); lo0 = split(old); T = P.T[lo]; tol = .0015
    if not len(T): return ['no base plate'], [], ex
    if np.abs(T.min((0, 1)) - (-.3, .5, .1)).max() > tol or np.abs(T.max((0, 1)) - (.3, 1.1, .13)).max() > tol: bad.append('base plate is not 600 x 600 x 30')
    else:
        for a in (-.29, -.21, .21, .29):
            for b in (-.29, -.15, .01, .16, .29):
                for x, y in ((a, b), (b, a)):
                    if hits(P.T, (x + .0013, .8 + y + .0007, .5), (0, 0, -1), .372) < 1 and hits(P.T, (x + .0013, .8 + y + .0007, .135), (0, 0, -1), .01) < 1: bad.append('plate has gaps')
    if len(P.T[~lo]) == 0 or not same(Item('a', P.T[~lo], {}, P.base[~lo]), Item('a', old.T[~lo0], {}, old.base[~lo0]), tol): keep.append('rubber sleeve changed')
    for q, q0 in ((lo, lo0), (~lo, ~lo0)):
        if len(P.base[q]) and np.abs(P.base[q] - old.base[q0][0]).max() > .02: keep.append('spring colour changed')
    return bad, keep, ex
run([V(f'frame {f}', f) for f in (1, 48, 60, 75, 100)], lambda v, it, inf: {K: None}, 1, custom)
