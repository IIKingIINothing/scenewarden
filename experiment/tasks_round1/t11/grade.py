import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

WANT = (0.80, 0.74, 0.58)
K = 1.4 / 1.2


def ref():
    me = bpy.data.meshes['Minute_Hand']
    for v in me.vertices:
        v.co.z *= K


class G(Grade):
    def compare(self, lab, exp, cand, probe):
        super().compare(lab, exp, cand, probe)
        if probe:
            return
        for e, c in self.pairs:
            if e.key.startswith('Dial_'):
                out = np.array([e.mw[0, 3], e.mw[1, 3], 0.0])
                out /= np.linalg.norm(out)
                A, N = c.tri()
                for i in sorted(set(c.mi[(N @ out > 0.7) & (A > 1e-9)].tolist())):
                    if i >= len(c.cols) or not iscol(c.cols[i], WANT):
                        b = c.cols[i] if i < len(c.cols) else None
                        self.add(self.dn, '%s has base colour %s, wanted %s' % (e.key, b and tuple(round(x, 3) for x in b), WANT))

    def judge_targets(self, lab, E, C, exp, cand, probe):
        bad, t = (self.kn if probe else self.dn), exp.tol
        for e in E:
            if e.key.startswith('Dial_'):
                self.add(self.kn, '%s: %s %s' % (lab, e.key, why(e, next((c for c in C if c.key == e.key), None), t, 1000)))
                C = [c for c in C if c.key != e.key]
                continue
            M = np.linalg.inv(e.mw)              # hand frame: pivot at 0, pointing along +z
            c = next((c for c in C if c.key == e.key), None) or \
                min(C, key=lambda c: np.abs(c.P.mean(0) - e.P.mean(0)).max(), default=None)
            if c is None or np.abs(c.P.mean(0) - e.P.mean(0)).max() > 2:
                self.add(bad, '%s: %s is missing' % (lab, e.key))
                continue
            C = [x for x in C if x is not c]
            q = c.P @ M[:3, :3].T + M[:3, 3]
            reach = np.hypot(q[:, 0], q[:, 2]).max()
            tip = q[q[:, 2].argmax()]
            if abs(reach - 1.4) > t or abs(tip[2] - 1.4) > t or abs(tip[0]) > 2 * t:
                self.add(bad, '%s: %s reaches %.1f mm from its pivot at %.1f deg to its proper direction, wanted 1400 at 0'
                         % (lab, e.key, reach * 1000, np.degrees(np.arctan2(tip[0], tip[2]))))
                continue
            w, d = np.abs(q[:, 0]).max(), np.abs(q[:, 1]).max()
            if abs(q[:, 2].min()) > t or not (0.06 - t < w < 0.06 * K + t) or not (0.015 - t < d < 0.015 * K + t):
                self.add(bad, '%s: %s changed shape beyond being lengthened from its pivot (width %.0f, thickness %.0f, tail %.0f mm)'
                         % (lab, e.key, 2000 * w, 2000 * d, -1000 * q[:, 2].min()))
            if set(matcount(c)) != set(matcount(e)):
                self.add(self.kn, '%s: material of %s changed' % (lab, e.key))
            if not (c.vp and c.rv):
                self.add(bad, '%s: %s is not visible in both viewport and render' % (lab, e.key))
        for c in C:
            self.add(self.kn, '%s: unexpected extra visible object %s' % (lab, c.key))


G(ref=ref, target=lambda e: e.key.startswith(('Minute_Hand_', 'Dial_')) and 'Tick' not in e.key,
  looks=lambda e: not e.key.startswith('Dial_'), frames=(1, 40, 90, 150, 200, 240), probes={
    'east clock moved, frame 60': (shift('Clock_East', (0.5, 0, 0.3)), 60),
    'south clock moved, frame 1': (shift('Clock_South', (0, -0.5, 0.3)), 1),
}).run()
