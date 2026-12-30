import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, o, inf):
    e = {k: [o[k].shift((1.5, 0, 0))] for k in o if k == 'BoardingLadder' or k.startswith('Ladder')}; e['Cowling'] = None; return e
def custom(v, o, c, extras, tol, inf):
    d, k = [], []; a = o['Cowling']
    def inside(x): return (x.lo > a.lo - .1).all() and (x.hi < a.hi + .1).all()
    mine = [x for x in extras if inside(x)] + ([c['Cowling']] if 'Cowling' in c else [])
    extras = [x for x in extras if not inside(x)]
    if not mine: return d, ['engine cowlings are gone'], extras
    m = pool(mine)
    def half(p, s):
        q = (p.T[..., 0].mean(1) * s) > 0; return Item('h', p.T[q], {}, p.base[q]) if q.any() else None
    for s, nm in ((-1, 'fuel-truck-side cowling'), (1, 'far-side cowling')):
        A, B = half(a, s), half(m, s)
        if B is None or not same(A, B, tol, False): k.append(f'{nm} changed shape or place'); continue
        if s < 0:
            if not is_rgb(B.base, (1, .35, 0)).all() and not v.probe: d.append(f'{nm} is not orange')
        elif np.abs(B.base - A.base[0]).max() > .02: k.append(f'{nm} changed colour')
    return d, k, extras
run([V(f'frame {f}', f) for f in (1, 6, 31)] + [V('aircraft rolled back', 9, shove('Aircraft', (0, 1.5, 0)))], expect, 34, custom)
