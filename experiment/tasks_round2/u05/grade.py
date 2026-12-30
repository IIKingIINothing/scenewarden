import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
from mathutils.bvhtree import BVHTree
W = ['StreetWall_Brick', 'StreetWall_Lining']; P = [f'Round{k}_1' for k in ('Window', 'Glass', 'Trim', 'Hood')]
def expect(v, o, inf):
    e = {k: [o[k].shift((-.8, 0, 0))] for k in P}
    for w in W: e[w] = None
    return e
def tree(items):
    T = np.concatenate([i.T for i in items]); n = len(T); return BVHTree.FromPolygons(T.reshape(-1, 3).tolist(), np.arange(n * 3).reshape(-1, 3).tolist())
def custom(v, o, c, extras, tol, inf):
    d, k = [], []; dx, dy, dz = np.array(o[W[0]].lo) * 0
    cz = 1.9 + 3.3; off = np.array(o[W[0]].c)  # wall centre, moves only if the wall moves
    for w, y0 in zip(W, (0, .20)):
        a = o[w]; rest = [x for x in c.values() if x.lo[1] > a.lo[1] - tol and x.hi[1] < a.hi[1] + tol and same_mats(x.mats, a.mats)]
        if not rest: k.append(f'{w} is gone or changed'); continue
        extras = [x for x in extras if x.key not in {r.key for r in rest}]
        b0, b1 = tree([a]), tree(rest); m = pool(rest)
        if np.abs(m.lo - a.lo).max() > tol or np.abs(m.hi - a.hi).max() > tol: k.append(f'{w} outline changed')
        hit = lambda b, x, z: b.ray_cast(Vector((x, a.lo[1] - .01, z)), Vector((0, 1, 0)), .5 * (a.hi[1] - a.lo[1]))[0] is not None
        new = np.array((-1.4, cz)); old = np.array((-.6, cz))
        for r, want in ((.0, False), (.25, False), (.46, False), (.55, True), (.7, True)):
            for t in np.linspace(0, 2 * np.pi, 17)[:-1] + .01:
                q = np.array((np.cos(t), np.sin(t))) * r
                if hit(b1, *(new + q)) != want: d.append(f'{w}: opening is not at the new place (r={r})'); break
                p = old + q
                if r <= .46 and np.hypot(*(p - new)) > .55 and not hit(b1, *p): d.append(f'{w}: old opening is still there'); break
        n = 0
        for x in np.arange(a.lo[0] + .05, a.hi[0], .11):
            for z in np.arange(a.lo[2] + .05, a.hi[2], .11):
                if min(np.hypot(x - new[0], z - new[1]), np.hypot(x - old[0], z - old[1])) < .56: continue
                n += hit(b0, x, z) != hit(b1, x, z)
        if n > 6: k.append(f'{w}: other openings changed ({n} sample points)')
    return d, k, extras
run([V('as is', 1)], expect, 14, custom)
