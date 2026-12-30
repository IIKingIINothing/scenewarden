import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

def ref():
    ob('Moon_Flat').delta_location[2] += 1.5


class G(Grade):
    def judge_targets(self, lab, E, C, exp, cand, probe):
        # a wire whose top stays nearer the grid is fine as long as it still ends on the flat
        for e in list(E):
            if 'Wire' in e.key:
                c = next((c for c in C if c.key == e.key), None)
                if c is not None and c.rv and c.vp and len(c.P):
                    lo, hi = c.P.min(0), c.P.max(0)
                    elo, ehi = e.P.min(0), e.P.max(0)
                    if abs(lo - elo).max() < exp.tol and abs(hi[:2] - ehi[:2]).max() < exp.tol and ehi[2] - 1.5 - exp.tol <= hi[2] <= ehi[2] + exp.tol:
                        E.remove(e); C.remove(c)
        super().judge_targets(lab, E, C, exp, cand, probe)


G(ref=ref, target=lambda e: e.key.startswith('Moon_Flat'), frames=(1, 15, 40, 50, 60, 70, 80, 90, 100, 110, 120), probes={
    'moon pushed sideways at frame 70': (shift('Moon_Flat', (0.5, 0, 0)), 70),
    'cloud pushed sideways at frame 70': (shift('Cloud_Flat', (0.5, 0, 0)), 70),
}).run()
