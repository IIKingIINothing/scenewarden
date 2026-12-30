import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

import re
WANT = (0.02, 0.10, 0.05)
FRONT = re.compile(r'Island_(Door|Drawer)_\d$')


class G(Grade):
    def compare(self, lab, exp, cand, probe):
        super().compare(lab, exp, cand, probe)
        if probe:
            return
        for e, c in self.pairs:
            if FRONT.match(e.key):
                used = sorted(set(c.mi.tolist()))
                bad = [c.cols[i] if i < len(c.cols) else None for i in used if not (i < len(c.cols) and iscol(c.cols[i], WANT))]
                if bad:
                    self.add(self.dn, '%s has base colour %s, wanted %s' % (e.key, [b and tuple(round(x, 3) for x in b) for b in bad], WANT))


t = lambda e: bool(FRONT.match(e.key))
G(ref=lambda: None, target=t, looks=lambda e: not t(e), probes={
    'island moved': (shift('Island_Root', (0.3, -0.2, 0.1)), 1),
    'island door 2 moved': (shift('Island_Door_2', (0.0, -0.3, 0.0)), 1),
    'island drawer 3 pulled out': (shift('Island_Drawer_3', (0.0, -0.3, 0.0)), 1),
    'base carcass 3 moved': (shift('Base_Carcass_3', (0.0, -0.3, 0.0)), 1),
}).run()
