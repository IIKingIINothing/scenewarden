import sys, os
for _p in (os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"), "/srv/blind/lib"):
    if os.path.exists(os.path.join(_p, "gradelib.py")):
        sys.path.insert(0, _p); break
from gradelib import *

BOAT = ('Lifeboat_Hull', 'Lifeboat_Canopy', 'Davit_Aft', 'Davit_Fwd')


def ref():
    bpy.context.view_layer.update()
    root = ob('Ship_Root')
    flip = Matrix.Scale(-1, 4, (0, 1, 0))
    for n in BOAT:
        o = ob(n)
        o.modifiers.clear()
        s = bpy.data.objects.new('REF_S_' + n, o.data.copy())
        s.data.transform(flip @ root.matrix_world.inverted() @ o.matrix_world)
        s.data.flip_normals()
        s.parent = root
        o.users_collection[0].objects.link(s)
    ob('Lifeboat_Hull').location.x += 3.0
    for n in ('Hose_Box_2', 'Vent_Cowl_2'):
        o = ob(n)
        m = o.matrix_world.copy()
        o.parent = root
        o.matrix_parent_inverse = root.matrix_world.inverted()
        o.matrix_world = m
    for n in ('Locker_P2_Lid', 'Locker_P2'):
        bpy.data.objects.remove(ob(n))


def half(items, inv, sign):
    """only the parts on the port (+1) or starboard (-1) side, in ship space"""
    r = []
    for i in items:
        y = i.P @ inv[1, :3] + inv[1, 3]
        k = (y[i.T].mean(1) * sign > 0) if len(i.T) else np.zeros(0, bool)
        if not k.any():
            continue
        u, t = np.unique(i.T[k], return_inverse=True)
        n = Item()
        for a in ('key', 'name', 'inst', 'type', 'sigs', 'cols', 'mw', 'vp', 'rv', 'data', 'own'):
            setattr(n, a, getattr(i, a))
        n._a, n.P, n.T, n.mi = None, i.P[u], t.reshape(-1, 3), i.mi[k]
        r.append(n)
    return r


class G(Grade):
    def judge_targets(self, lab, E, C, exp, cand, probe):
        bad = self.kn if probe else self.dn
        for c in list(C):
            if c.name in ('Locker_P2', 'Locker_P2_Lid'):
                C.remove(c)
                self.add(bad, '%s: %s is still there' % (lab, c.key))
        # parts that matched the reference one to one are put back, or the other halves would look unpaired
        for e, c in self.pairs:
            if self.target(e):
                E.append(e)
                C.append(c)
        inv = np.linalg.inv(exp.helpers['Ship_Root'])
        for sign, side, l in ((1, 'port', bad), (-1, 'starboard', self.kn)):
            p, stray = group_same(half(E, inv, sign), half(C, inv, sign), exp.tol, exp.mm)
            for x in p:
                self.add(l, '%s: %s boat: %s' % (lab, side, x))
            for s in stray:
                self.add(l if s.name in BOAT else self.kn, '%s: %s side: %s is not where anything should be' % (lab, side, s.key))

    def extra(self):
        """canopy and davits still ride on the port boat"""
        if not self.base_ok:
            return
        X, Y = self.X['frame 1'], self.Y['frame 1']
        inv = np.linalg.inv(X.helpers['Ship_Root'])
        E = [e for e in X.items if self.target(e) and not e.key.startswith('REF_S_')]
        hull = bvh([e for e in E if e.key == 'Lifeboat_Hull'])
        own = [c.own for c in half(Y.items, inv, 1) if c.type == 'MESH' and not far([c], hull, X.tol)]
        if not own:
            self.info.append('port hull object not identified; riding test skipped')
            return
        load(self.cand)
        setf(1)
        chain, o = [], bpy.data.objects.get(own[0])
        while o and o.name != 'Ship_Root':
            chain.append(o.name)
            o = o.parent
        d = np.array((0.5, 0, 0.25))
        for e in E:
            e.P = e.P + d
            e._a = None
        p = ['the port boat has no object of its own']
        for n in chain:
            load(self.cand)
            setf(1)
            shift(n, tuple(d))()
            setf(1)
            Z = Snap()
            # whatever changed on the port side has to equal the shifted boat
            _, ue, left = match(list(Y.items), Z.items, X.tol)
            p, stray = group_same(E, half(left, inv, 1), X.tol, X.mm)
            if not p:
                return
        self.add(self.kn, 'moving the port boat (%s) no longer carries its canopy and davits: %s' % (own[0], p[0]))


G(ref=ref, target=lambda e: e.key in BOAT or e.key.startswith('REF_S_'), frames=(1, 20, 40, 60, 80, 100, 120), probes={
    'ship moved, frame 1': (shift('Ship_Root', (1.0, 0.5, 0)), 1),
    'ship moved, frame 50': (shift('Ship_Root', (1.0, 0.5, 0)), 50),
    'locker P1 moved': (shift('Locker_P1', (0.2, 0, 0)), 1),
}).run()
