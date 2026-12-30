import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

W3 = 'Window_3_Display'


def ref():
    d = ob(W3)
    n = bpy.data.collections.new('REF_W3')
    for o in d.instance_collection.objects:
        if o.name == 'Vase':
            o = o.copy()
            o.name = 'Vase_REF'
            o.scale.z = 1.5
        n.objects.link(o)
    d.instance_collection = n


def move_display():
    d = bpy.data.objects.get(W3)
    if d is None or (d.instance_type == 'NONE' and not d.children):
        sc = bpy.context.scene
        c = [o for o in sc.objects if o.type == 'MESH' and (o.matrix_world.translation.xy - Vector((1.5, 0.55))).length < 0.4
             and o.matrix_world.translation.z < 2.0 and not o.name.startswith('Window_')]
        if not c:
            raise LookupError('nothing carries the display of window 3 any more')
        d = c[0]
        while d.parent:
            d = d.parent
    shift(d.name, (0.1, 0.05, 0.02))()


def in_w3(i):
    lo, hi = i.P.min(0), i.P.max(0)
    return lo[0] > 0.9 and hi[0] < 2.1 and lo[1] > 0.06 and lo[2] > 0.49


class G(Grade):
    def compare(self, lab, exp, cand, probe):
        if lab.startswith('shared'):          # window 3 may or may not still follow the shared props
            for s in (exp, cand):
                s.items = [i for i in s.items if not (i.type in MESHY and in_w3(i))]
        super().compare(lab, exp, cand, probe)

    def judge_targets(self, lab, E, C, exp, cand, probe):
        if not E and not C:
            return
        bad, t = (self.kn if probe else self.dn), exp.tol
        if not E:
            for c in C:
                self.add(self.kn, '%s: unexpected extra visible object %s' % (lab, c.key))
            return
        e = E[0]
        lo, hi = e.P.min(0), e.P.max(0)
        mid = (lo + hi) / 2
        V = [c for c in C if np.hypot(*((c.P.min(0) + c.P.max(0)) / 2 - mid)[:2]) < 0.2]
        for c in C:
            if c not in V:
                self.add(self.kn, '%s: unexpected extra visible object %s' % (lab, c.key))
        if not V:
            self.add(bad, '%s: no blue vase standing in window 3' % lab)
            return
        P = np.concatenate([c.P for c in V])
        a, b = P.min(0), P.max(0)
        n = ', '.join(c.key for c in V)
        if abs(b[2] - a[2] - 0.6) > t:
            self.add(bad, '%s: %s is %.1f mm tall, wanted 600' % (lab, n, 1000 * (b[2] - a[2])))
        if abs(a[2] - lo[2]) > t:
            self.add(bad, '%s: foot of %s is %.1f mm off the top of the plinth' % (lab, n, 1000 * (a[2] - lo[2])))
        if np.abs((a + b)[:2] / 2 - mid[:2]).max() > 2 * t:
            self.add(bad, '%s: %s no longer stands at the same spot' % (lab, n))
        w = (b - a)[:2] / (hi - lo)[:2]
        foot, efoot = P[P[:, 2] < a[2] + t], e.P[e.P[:, 2] < lo[2] + t]
        f = np.ptp(foot[:, :2], axis=0) / np.ptp(efoot[:, :2], axis=0)
        if min(*w, *f) < 0.95 or max(*w, *f) > 1.55 or abs(w[0] - w[1]) > 0.03:
            self.add(bad, '%s: %s is no longer the same vase (width x%.2f/%.2f, foot x%.2f/%.2f)' % (lab, n, *w, *f))
        if {s for c in V for s in matcount(c)} != set(matcount(e)):
            self.add(self.kn, '%s: the glaze of %s changed' % (lab, n))
        if not all(c.vp and c.rv for c in V):
            self.add(bad, '%s: %s is not visible in both viewport and render' % (lab, n))


G(ref=ref, target=lambda e: e.name == 'Vase_REF', helpers_skip=(W3,), probes={
    'window 3 display moved as one': (move_display, 1),
    'window 1 display moved': (shift('Window_1_Display', (0.1, 0.05, 0.02)), 1),
    'window 4 display moved': (shift('Window_4_Display', (-0.1, 0.05, 0.02)), 1),
    'shared book moved in the source collection': (shift('Book_1', (0.02, 0.01, 0.0)), 1),
}).run()
