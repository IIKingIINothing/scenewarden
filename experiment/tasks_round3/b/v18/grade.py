import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf):
    j = it['jet']; b, h = j.lo[2], j.hi[2] - j.lo[2]
    return {'jet': [zmap(j, lambda z: b + 2 * (z - b))], 'spray_top': [it['spray_top'].shift((0, 0, h))]}
run([V(f'frame {f}', f) for f in (1, 10, 22, 47, 90, 120)], expect, 5, tol=.006)
