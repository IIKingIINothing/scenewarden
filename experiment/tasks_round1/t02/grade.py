import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

STAIR = ('Treads', 'Tread_Brackets', 'Balusters', 'Baluster_Knobs')


def ref():
    s = ob('Stair_Settings')
    s['riser_mm'] = 200.0
    s['cellar_riser_mm'] = 180.0
    for i in range(1, 9):
        o = ob('Cellar_Step_%d' % i)
        for d in o.animation_data.drivers:
            d.driver.variables[0].targets[0].data_path = '["cellar_riser_mm"]'
    s.update_tag()


class G(Grade):
    def extra(self):
        """Some control must still drive a flight: turning every numeric custom property in turn, at least one
        has to change the rise of the spiral or of the cellar flight, evenly and without tearing anything apart."""
        load(self.cand)
        props = [(o.name, k) for o in bpy.data.objects for k in o.keys()
                 if isinstance(o[k], (int, float)) and not isinstance(o[k], bool) and k != 'turn_deg']
        X = self.X['frame 1']
        ok, seen = False, []
        for n, k in props:
            load(self.cand)
            o = bpy.data.objects[n]
            o[k] = type(o[k])(o[k] + 10)
            o.update_tag()
            setf(1)
            Y = Snap()
            _, ue, left = match(X.items, Y.items, X.tol)
            names = {e.key for e in ue}
            if not names:
                continue
            seen.append('%s["%s"]' % (n, k))
            sp = {x for x in names if x in STAIR}
            ce = {x for x in names if x.startswith('Cellar_') and x != 'Cellar_Floor'}
            if names - sp - ce:
                continue
            good = True
            if sp and self.base_ok:
                r = [Y.by[s].P.reshape(14, -1, 3) for s in STAIR if s in Y.by and len(Y.by[s].P) % 14 == 0]
                rises = [np.diff(q[:, :, 2].max(1)) for q in r]
                good &= bool(rises) and np.ptp(np.concatenate(rises)) < 2 * X.tol
            if ce:
                d = {}
                for x in ce:
                    e, c = X.by[x], Y.by.get(x)
                    if c is None:
                        good = False
                        break
                    i = int(re.search(r'_(\d)', x).group(1))
                    d.setdefault(i, []).append(float((c.P - e.P)[:, 2].mean()) / i)
                v = [q for l in d.values() for q in l]
                good &= bool(v) and np.ptp(v) < X.tol and len(ce) == 32
            ok |= good
        if not ok:
            self.add(self.kn, 'no setting drives the rise of either flight any more (riser_mm control is dead)%s' %
                     ('; %s moves parts unevenly' % seen if seen else ''))


import re
G(ref=ref, target=lambda e: e.key in STAIR, helpers_skip=('Step_Offset',), probes={
    'turn_deg set to 30': (setprop('Stair_Settings', 'turn_deg', 30.0), 1),
    'cellar step 3 moved': (shift('Cellar_Step_3', (0.3, 0, 0)), 1),
}).run()
