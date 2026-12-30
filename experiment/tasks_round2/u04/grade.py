import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
N = 'Cube.007'
def expect(v, o, inf):
    p = o[N]; z0, z1 = p.lo[2], p.hi[2]; h = z1 - z0; up = lambda f: Item(N, p.T + np.stack([p.T[..., 0] * 0, p.T[..., 0] * 0, f(p.T[..., 2] - z0)], -1), p.mats, p.base)
    # stretched evenly, or shaft lengthened with the cap left as is
    e = {N: [up(lambda z: z * 10 / h), up(lambda z: np.where(z > 14, 10., 0.))]}
    for k in ('LampBody_2', 'LampLens_2'): e[k] = [o[k].shift((0, 0, 10))]
    return e
run([V('as is', 1), V('paddock fence moved', 1, shove('PaddockFence', (30, 0, 0)))], expect, 1800, unit=.001)
