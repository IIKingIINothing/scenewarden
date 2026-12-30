import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

import re
LOOSE = ('Air_Hose', 'Camera_Inspection', 'Spot_Work')     # aimed at the tool: may aim anywhere at the cup/flange
R, H = 0.040, 0.120


def ref():
    g = ob('Gripper_Body')
    me = bpy.data.meshes.new('REF_cup')
    n = 48
    a = np.arange(n) * 2 * np.pi / n
    v = [(R * np.cos(x), R * np.sin(x), z) for z in (-H, 0.0) for x in a]
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me.from_pydata([tuple(map(float, p)) for p in v], [], f)
    g.data = me
    for x in ('Gripper_Pad_L', 'Gripper_Pad_R', 'Gripper_Finger_L', 'Gripper_Finger_R'):
        bpy.data.objects.remove(ob(x))


class G(Grade):
    def seg(self, p, lo=-H, hi=0.03):
        """distance of a point (tool frame) from the cup-and-flange axis"""
        return np.hypot(np.hypot(p[0], p[1]), max(lo - p[2], 0, p[2] - hi))

    def judge_targets(self, lab, E, C, exp, cand, probe):
        t = exp.tol
        bad = self.kn if probe else self.dn
        M = exp.by['Gripper_Body'].mw            # flange outer face, +z towards the robot
        Mi = np.linalg.inv(M)
        for e in list(E):
            if e.key not in LOOSE:
                continue
            E.remove(e)
            c = next((c for c in C if c.key == e.key), None)
            if c is None or c.type != e.type or c.vp != e.vp or c.rv != e.rv or c.data != e.data or matcount(c) != matcount(e):
                if c is not None:
                    C.remove(c)
                self.add(self.kn, '%s: %s %s' % (lab, e.key, why(e, c, t, 1000)))
                continue
            C.remove(c)
            if e.key == 'Air_Hose':
                def ends(i):
                    d = np.linalg.norm(i.P - e.mw[:3, 3], axis=1)
                    k = np.argsort(d)
                    h = len(k) // 2
                    return i.P[k[:h]].mean(0), i.P[k[h:]].mean(0)
                (a, b), (a2, b2) = ends(e), ends(c)
                if np.linalg.norm(a - a2) > 2 * t:
                    self.add(self.kn, '%s: fixed end of the air hose moved' % lab)
                q = Mi[:3, :3] @ b2 + Mi[:3, 3]
                if self.seg(q) > R + 0.005:
                    self.add(self.kn, '%s: air hose no longer ends at the tool (%.0f mm away)' % (lab, 1000 * self.seg(q)))
            else:
                o, z = c.P[0], c.P[3] - c.P[0]
                if np.linalg.norm(o - e.P[0]) > t:
                    self.add(self.kn, '%s: %s moved' % (lab, e.key))
                o2 = Mi[:3, :3] @ o + Mi[:3, 3]
                d2 = -(Mi[:3, :3] @ z)
                pts = [np.array((0, 0, h)) for h in np.linspace(-H, 0.03, 16)]
                k = [max(0.0, float(np.dot(p - o2, d2) / np.dot(d2, d2))) for p in pts]
                m = min(np.linalg.norm(o2 + s * d2 - p) for s, p in zip(k, pts))
                if m > R + 0.005:
                    self.add(self.kn, '%s: %s no longer aims at the tool (misses by %.0f mm)' % (lab, e.key, m * 1000))
        if not E and not C:
            return
        near = []
        for c in C:
            q = c.P @ Mi[:3, :3].T + Mi[:3, 3]
            if np.linalg.norm(q, axis=1).min() > 0.4 and not c.name.startswith('Gripper'):
                self.add(self.kn, '%s: unexpected extra visible object %s' % (lab, c.key))
            else:
                near.append((c, q))
        if not near:
            self.add(bad, '%s: no vacuum cup on the flange' % lab)
            return
        old = [c.key for c, q in near if re.match(r'Gripper_(Finger|Pad)_[LR]$', c.name)]
        if old:
            self.add(bad, '%s: parts of the old gripper are still there: %s' % (lab, ', '.join(old)))
        for c, q in near:
            if not (c.vp and c.rv):
                self.add(bad, '%s: %s is not visible in both viewport and render' % (lab, c.key))
        names = ', '.join(c.key for c, q in near)
        Q = np.concatenate([q for c, q in near])
        r = np.hypot(Q[:, 0], Q[:, 1])
        z0, z1 = Q[:, 2].min(), Q[:, 2].max()
        if abs(z1) > t or abs(z0 + H) > t:
            self.add(bad, '%s: %s spans %.1f to %.1f mm below the flange face, wanted 0 to 120' % (lab, names, -z1 * 1000, -z0 * 1000))
            return
        if r.max() > R + t:
            self.add(bad, '%s: %s reaches %.1f mm from the flange axis, wanted a 40 mm radius centred on it' % (lab, names, r.max() * 1000))
            return
        for z, w in ((0.0, 'top'), (-H, 'bottom')):
            s = (abs(Q[:, 2] - z) < t) & (abs(r - R) < 2 * t)
            an = np.sort(np.arctan2(Q[s, 1], Q[s, 0]))
            if s.sum() < 8 or max(np.diff(an).max(), an[0] + 2 * np.pi - an[-1]) > 0.8:
                self.add(bad, '%s: %s has no full 80 mm circle at its %s end' % (lab, names, w))
                return
            A = 0.0
            for c, q in near:
                f = np.all(abs(q[c.T][:, :, 2] - z) < t, axis=1)
                A += c.tri()[0][f].sum()
            if A < 0.8 * np.pi * R * R:
                self.add(bad, '%s: %s is open at its %s end' % (lab, names, w))
        if ((r > 2 * t) & (r < R - 2 * t) & (Q[:, 2] < -2 * t) & (Q[:, 2] > -H + 2 * t)).any():
            self.add(bad, '%s: %s is not a plain cylinder' % (lab, names))


t = lambda e: e.key.startswith('Gripper') or e.key in LOOSE
G(ref=ref, target=t, frames=(1, 20, 40, 60, 80, 100), probes={
    'whole robot moved, frame 1': (shift('Robot_Rig', (0.2, 0.3, 0.1)), 1),
    'whole robot moved, frame 70': (shift('Robot_Rig', (0.2, -0.3, 0.1)), 70),
}).run()
