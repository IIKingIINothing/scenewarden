import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
CAPS = ['valve cap', 'valve cap.001', 'valve cap.002']; GREEN = (.05, .5, .1)
def expect(v, it, inf): return {k: [recol(it[k], GREEN, .005)] for k in CAPS}
def custom(v, oi, ci, ex, tol, inf):
    want = pool([oi['gas bottle.002'], oi['valve cap.002']]).shift((.4, 0, 0)); near = lambda x: np.abs(x.c[:2] - want.c[:2]).max() < .05
    mine = [x for x in ex if near(x)]; rest = [x for x in ex if not near(x)]
    if not mine: return ['no fourth bottle at the right spot'], [], rest
    p = pool(mine); bad = []
    if not same(want, p, .003, False): bad.append('fourth bottle or cap differs from the others or is misplaced')
    z = p.T[..., 2].max(1); c = z > 1.465; b = z < 1.455   # what lies exactly on the joint is hidden
    if not c.any() or not is_rgb(p.base[c], GREEN).all(): bad.append('fourth cap is not green')
    if not b.any() or np.abs(p.base[b] - oi['gas bottle.002'].base[0]).max() > .02: bad.append('fourth bottle has another colour')
    return bad, [], rest
run([V('frame 1', 1), V('frame 50', 50)], expect, 5, custom)
