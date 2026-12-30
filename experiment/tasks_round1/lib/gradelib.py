"""Shared machinery for the grade.py files: load files, take evaluated snapshots, compare."""
import bpy, sys, json, os, traceback
import numpy as np
from collections import Counter
from mathutils import Matrix, Vector, Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

TOL_M = 0.00125          # "about 1 mm", in metres


def tol():
    s = bpy.context.scene.unit_settings
    return TOL_M / (s.scale_length or 1.0)


def load(path):
    bpy.ops.wm.open_mainfile(filepath=path, load_ui=False, use_scripts=False)


def setf(f):
    bpy.context.view_layer.update()
    bpy.context.scene.frame_set(int(f))
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- materials
def _v(x):
    if isinstance(x, (int, float)):
        return round(float(x), 4)
    if isinstance(x, str) or x is None:
        return x
    if hasattr(x, '__len__'):
        return tuple(round(float(a), 4) for a in x)
    return getattr(x, 'name', str(x))


def matsig(m):
    """What the material looks like when rendered; independent of its name."""
    if m is None:
        return 'none'
    nt = m.node_tree
    if not nt or not nt.nodes:
        return ('flat', _v(m.diffuse_color), _v(m.metallic), _v(m.roughness))
    out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
    if not out:
        return 'no output'
    seen = {}

    def walk(n):
        if n.as_pointer() in seen:
            return ('ref', seen[n.as_pointer()])
        seen[n.as_pointer()] = len(seen)
        ins = []
        for s in n.inputs:
            if s.is_linked:
                l = s.links[0]
                ins.append((s.identifier, l.from_socket.identifier, walk(l.from_node)))
            elif hasattr(s, 'default_value') and s.enabled:
                ins.append((s.identifier, _v(s.default_value)))
        o = ()
        if not n.inputs:
            o = tuple(_v(s.default_value) for s in n.outputs if hasattr(s, 'default_value'))
        return (n.type, tuple(ins), o)
    return repr(walk(out))


def _sockcol(s, ob):
    for _ in range(20):
        if not s.is_linked:
            v = s.default_value
            return tuple(v)[:3] if hasattr(v, '__len__') else (v, v, v)
        l = s.links[0]
        n = l.from_node
        if n.type == 'REROUTE':
            s = n.inputs[0]
        elif n.type in ('RGB', 'VALUE'):
            v = n.outputs[0].default_value
            return tuple(v)[:3] if hasattr(v, '__len__') else (v, v, v)
        elif n.type == 'OBJECT_INFO' and l.from_socket.name == 'Color':
            return tuple(ob.color)[:3]
        elif n.type == 'COMBINE_COLOR' and n.mode == 'RGB':
            return tuple(_sockcol(i, ob)[0] for i in n.inputs[:3])
        elif n.type == 'MIX' and n.data_type == 'RGBA' and n.blend_type == 'MIX':
            f = next(i for i in n.inputs if i.enabled and 'Factor' in i.name)
            a, b = [i for i in n.inputs if i.enabled and i.name in 'AB']
            f = _sockcol(f, ob)[0]
            a, b = _sockcol(a, ob), _sockcol(b, ob)
            return tuple(x * (1 - f) + y * f for x, y in zip(a, b))
        else:
            return None
    return None


def basecol(m, ob):
    """Base colour of the surface shader actually connected to the output, or None."""
    if m is None:
        return None
    nt = m.node_tree
    if not nt or not nt.nodes:
        return tuple(m.diffuse_color)[:3]
    out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
    if not out or not out.inputs['Surface'].is_linked:
        return None
    n = out.inputs['Surface'].links[0].from_node
    while n.type == 'REROUTE' and n.inputs[0].is_linked:
        n = n.inputs[0].links[0].from_node
    s = n.inputs.get('Base Color') or n.inputs.get('Color')
    return _sockcol(s, ob) if s else None


def iscol(c, want, t=0.004):
    return c is not None and all(abs(a - b) <= t for a, b in zip(c, want))


# ---------------------------------------------------------------- snapshot
class Item:
    __slots__ = ('key', 'name', 'inst', 'type', 'P', 'T', 'mi', 'sigs', 'cols', 'mw', 'vp', 'rv', 'data', '_a', 'own')

    def tri(self):
        """world triangle areas and normals"""
        if self._a is None:
            if len(self.T):
                a, b, c = (self.P[self.T[:, i]] for i in range(3))
                n = np.cross(b - a, c - a) * (-1 if np.linalg.det(self.mw[:3, :3]) < 0 else 1)
                l = np.linalg.norm(n, axis=1)
                self._a = (l / 2, n / np.maximum(l, 1e-20)[:, None])
            else:
                self._a = (np.zeros(0), np.zeros((0, 3)))
        return self._a

    def area_by_sig(self):
        A = self.tri()[0]
        r = Counter()
        for i in np.unique(self.mi) if len(self.mi) else []:
            r[self.sigs[i] if i < len(self.sigs) else 'none'] += float(A[self.mi == i].sum())
        return r


MESHY = ('MESH', 'CURVE', 'FONT', 'SURFACE', 'META')


def _mk(ob, mw, inst, vp, rv, me_ob=None):
    it = Item()
    it.name, it.inst, it.type, it.vp, it.rv = ob.name, inst, ob.type, vp, rv
    it.key = (inst + ' > ' if inst else '') + ob.name
    it.own = ob.name
    it.mw = np.array(mw)
    it._a = None
    it.T = np.zeros((0, 3), int)
    it.mi = np.zeros(0, int)
    it.sigs, it.cols, it.data = [], [], None
    if ob.type in MESHY:
        try:
            me = ob.data if ob.type == 'MESH' else ob.to_mesh()
        except RuntimeError:
            me = None
        if me is None or len(me.vertices) == 0:
            it.P = np.zeros((0, 3))
            return it
        co = np.empty(len(me.vertices) * 3, 'f')
        me.vertices.foreach_get('co', co)
        co = co.reshape(-1, 3).astype(float)
        it.P = co @ it.mw[:3, :3].T + it.mw[:3, 3]
        me.calc_loop_triangles()
        n = len(me.loop_triangles)
        t = np.empty(n * 3, 'i')
        me.loop_triangles.foreach_get('vertices', t)
        it.T = t.reshape(-1, 3)
        mi = np.empty(n, 'i')
        me.loop_triangles.foreach_get('material_index', mi)
        mats = list(me.materials)
        for i, s in enumerate(ob.material_slots):
            if s.link == 'OBJECT':
                while len(mats) <= i:
                    mats.append(None)
                mats[i] = s.material
        if mats:
            mi = np.minimum(mi, len(mats) - 1)
        it.mi = mi
        it.sigs = [matsig(m) for m in mats]
        it.cols = [basecol(m, ob) for m in mats]
        if ob.type != 'MESH':
            ob.to_mesh_clear()
    else:
        o = it.mw[:3, 3]
        ax = it.mw[:3, :3] / np.maximum(np.linalg.norm(it.mw[:3, :3], axis=0), 1e-12)
        s = 1.0 / (bpy.context.scene.unit_settings.scale_length or 1)
        it.P = np.array([o] + [o + ax[:, i] * s for i in range(3)])
        d = ob.data
        if ob.type == 'LIGHT':
            it.data = (d.type, _v(d.energy), _v(d.color))
        elif ob.type == 'CAMERA':
            it.data = (d.type, _v(d.lens), _v(d.sensor_width), _v(d.shift_x), _v(d.shift_y), _v(d.ortho_scale))
    return it


class Snap:
    def __init__(self):
        dg = bpy.context.evaluated_depsgraph_get()
        sc, vl = bpy.context.scene, bpy.context.view_layer
        rend = set()

        def walk(lc):
            if lc.exclude or lc.collection.hide_render:
                return
            rend.update(o.name for o in lc.collection.objects)
            for k in lc.children:
                walk(k)
        walk(vl.layer_collection)

        def shown(o):
            return not o.hide_render and (o.type not in MESHY or o.visible_camera)
        self.items, have, self.helpers, seen = [], set(), {}, Counter()
        for i in dg.object_instances:
            o = i.object
            if i.is_instance:
                par = i.parent.name
                rv = shown(o) and par in rend and not i.parent.hide_render
            else:
                par = ''
                rv = shown(o) and o.name in rend
                have.add(o.name)
                if not i.show_self:
                    continue
            if o.type in ('MESH', 'CURVE', 'FONT', 'SURFACE', 'META', 'LIGHT', 'CAMERA'):
                it = _mk(o, i.matrix_world, par, True, rv)
                it.own = par or o.name
                if o.type in MESHY and not len(it.P):
                    continue
                if o.type in MESHY and not len(it.T) and o.type != 'MESH':
                    continue
                seen[it.key] += 1
                if seen[it.key] > 1:
                    it.key += ' #%d' % seen[it.key]
                self.items.append(it)
            elif not i.is_instance:
                self.helpers[o.name] = np.array(i.matrix_world)
        for o in vl.objects:            # hidden in the viewport but would still render
            if o.name not in have and o.name in rend and o.type in MESHY + ('LIGHT',) and shown(o):
                it = _mk(o, o.matrix_world, '', False, True)
                if o.type not in MESHY or len(it.P):
                    self.items.append(it)
        self.by = {i.key: i for i in self.items}
        self.scene = dict(camera=sc.camera.name if sc.camera else None, start=sc.frame_start, end=sc.frame_end,
                          fps=sc.render.fps, unit=round(sc.unit_settings.scale_length, 6),
                          resolution=(sc.render.resolution_x, sc.render.resolution_y))
        self.tol = tol()
        self.mm = 1000.0 * (sc.unit_settings.scale_length or 1)


def samegeo(a, b, t):
    if a.type != b.type or len(a.P) != len(b.P):
        return False
    if not len(a.P) or np.abs(a.P - b.P).max() <= t:
        return True
    if np.abs(a.P.min(0) - b.P.min(0)).max() > t or np.abs(a.P.max(0) - b.P.max(0)).max() > t:
        return False
    if a.type not in MESHY:
        return False
    for x, y in ((a, b), (b, a)):
        k = KDTree(len(y.P))
        for i, p in enumerate(y.P):
            k.insert(p, i)
        k.balance()
        if any(k.find(p)[2] > t for p in x.P):
            return False
    return True


def matcount(i):
    c = Counter()
    for k in i.mi:
        c[i.sigs[k] if k < len(i.sigs) else 'none'] += 1
    return c


def same(a, b, t, mats=True):
    return (samegeo(a, b, t) and a.vp == b.vp and a.rv == b.rv and a.data == b.data
            and (not mats or matcount(a) == matcount(b)))


def why(e, c, t, mm):
    if c is None:
        return 'is missing (deleted, hidden or no longer in the scene)'
    if e.rv != c.rv or e.vp != c.vp:
        return 'visibility changed (viewport %s->%s, render %s->%s)' % (e.vp, c.vp, e.rv, c.rv)
    if e.type != c.type:
        return 'changed type'
    if not samegeo(e, c, t):
        if len(e.P) == len(c.P):
            d = c.P - e.P
            m = d.mean(0)
            if np.abs(d - m).max() <= t:
                return 'is displaced by (%.1f, %.1f, %.1f) mm' % tuple(m * mm)
            return 'is moved, turned or reshaped (up to %.1f mm)' % (np.linalg.norm(d, axis=1).max() * mm)
        return 'has different geometry (%d vertices, expected %d)' % (len(c.P), len(e.P))
    if e.data != c.data:
        return 'lamp/camera settings changed'
    return 'material looks different'


def match(E, C, t, mats=lambda e: True):
    """Pair expected and candidate items: by key first, then by identical geometry and look."""
    CB = {}
    for c in C:
        CB.setdefault(c.key, c)
    used, pairs, ue = set(), [], []
    for e in E:
        c = CB.get(e.key)
        if c is not None and id(c) not in used and same(e, c, t, mats(e)):
            used.add(id(c))
            pairs.append((e, c))
        else:
            ue.append(e)
    left = [c for c in C if id(c) not in used]
    ue2 = []
    for e in ue:
        for c in left:
            if same(e, c, t, mats(e)):
                left.remove(c)
                pairs.append((e, c))
                break
        else:
            ue2.append(e)
    return pairs, ue2, left


# ---------------------------------------------------------------- loose "same surface" comparison
def bvh(items):
    V, T, o = [], [], 0
    for i in items:
        V += [tuple(p) for p in i.P]
        T += [tuple(int(x) + o for x in t) for t in i.T]
        o += len(i.P)
    return BVHTree.FromPolygons(V, T, all_triangles=True) if T else None


def far(items, tree, t):
    """vertices of items further than t from the tree's surface -> [(name, dist, point)]"""
    r = []
    for i in items:
        if tree is None:
            r.append((i.key, float('inf'), tuple(i.P[0])))
            continue
        w = max(((tree.find_nearest(Vector(p))[3], tuple(p)) for p in i.P), default=(0, None))
        if w[0] > t:
            r.append((i.key, w[0], w[1]))
    return r


def group_same(E, C, t, mm, mats=True):
    """Do the two groups of meshes cover the same surfaces with the same look, however they are divided up?
    Returns (problems, stray): stray = candidate items wholly unrelated to the expected surfaces."""
    probs = []
    tE, tC = bvh(E), bvh(C)
    stray = []
    for c in C:
        if tE is None or all(tE.find_nearest(Vector(p))[3] > t for p in c.P):
            stray.append(c)
    for n, d, p in far(E, tC, t):
        probs.append('%s is not where/what it should be (off by %s)' % (n, 'everything' if d == float('inf') else '%.1f mm' % (d * mm)))
    for n, d, p in far([c for c in C if c not in stray], tE, t):
        probs.append('%s has geometry %.1f mm away from where any should be' % (n, d * mm))
    if not probs:
        C2 = [c for c in C if c not in stray]
        a, b = Counter(), Counter()
        for i in E:
            a.update(i.area_by_sig())
        for i in C2:
            b.update(i.area_by_sig())
        if mats:
            for k in set(a) | set(b):
                if abs(a[k] - b[k]) > 0.02 * max(a[k], b[k]) and abs(a[k] - b[k]) > 1e-9:
                    probs.append('surface area per material differs (missing, doubled or wrongly coloured parts among %s)' %
                                 ', '.join(sorted({i.key for i in C2})[:6]))
                    break
        elif abs(sum(a.values()) - sum(b.values())) > 0.02 * sum(a.values()):
            probs.append('surface area differs (missing or doubled parts)')
        if any(not (i.rv and i.vp) for i in C2):
            probs.append('%s is not visible in both viewport and render' % ', '.join(i.key for i in C2 if not (i.rv and i.vp)))
    return probs, stray


# ---------------------------------------------------------------- probes
ALIAS = {}      # original name -> name in the candidate, for objects the candidate renamed or replaced


def ob(n):
    o = bpy.context.scene.objects.get(n) or bpy.data.objects.get(n) or bpy.data.objects.get(ALIAS.get(n, ''))
    if not o:
        raise LookupError('object "%s" no longer exists' % n)
    return o


def shift(n, d):
    """Move an object by a world-space vector."""
    def f():
        o = ob(n)
        bpy.context.view_layer.update()
        o.matrix_world = Matrix.Translation(d) @ o.matrix_world
    return f


def turn(n, ax, a):
    """Turn an object about its own origin's local axis."""
    def f():
        o = ob(n)
        bpy.context.view_layer.update()
        o.matrix_basis = o.matrix_basis @ Matrix.Rotation(a, 4, ax)
    return f


def setprop(n, p, v):
    def f():
        o = ob(n)
        if p not in o:
            raise LookupError('custom property "%s" on %s no longer exists' % (p, n))
        o[p] = type(o[p])(v)
        o.update_tag()
    return f


class Grade:
    """frames: checked as is.  probes: {label: (mutate, frame)} run on reference and candidate alike.
    ref: function performing a correct edit on the opened original; expected state = its evaluation.
    target(item): items that the request is about.  Everything else must match the reference."""

    def __init__(self, ref, target, frames=(1,), probes=None, looks=lambda e: True, helpers_skip=()):
        a = sys.argv[sys.argv.index('--') + 1:]
        self.orig, self.cand, self.out = [os.path.abspath(x) for x in a[:3]]
        self.ref, self.target, self.frames, self.probes = ref, target, frames, probes or {}
        self.looks, self.helpers_skip = looks, helpers_skip
        self.dn, self.kn, self.info = [], [], []
        self.base_ok = True

    def add(self, l, s):
        if s not in l:
            l.append(s)

    def snaps(self, path, ref=None, X=None):
        r = {}
        ALIAS.clear()
        load(path)
        if ref:
            ref()
        for f in self.frames:
            setf(f)
            r['frame %d' % f] = Snap()
        if X:
            k = 'frame %d' % self.frames[0]
            for e, c in match(X[k].items, r[k].items, X[k].tol, self.looks)[0]:
                if e.key != c.key and not e.inst and not c.inst:
                    ALIAS[e.name] = c.name
        for n, (mut, f) in self.probes.items():
            load(path)
            if ref:
                ref()
            setf(f)
            try:
                mut()
            except LookupError as e:
                r[n] = str(e)
                continue
            bpy.context.view_layer.update()
            r[n] = Snap()
        return r

    def judge_targets(self, lab, E, C, exp, cand, probe):
        """default: the unmatched target items must cover the same surfaces"""
        if not E and not C:
            return
        p, stray = group_same(E, C, exp.tol, exp.mm)
        for x in p:
            self.add(self.kn if probe else self.dn, '%s: %s' % (lab, x))
        for s in stray:
            if any(s.key == e.key for e in E):
                self.add(self.kn if probe else self.dn, '%s: %s is not where it should be' % (lab, s.key))
            else:
                self.add(self.kn, '%s: unexpected extra visible object %s' % (lab, s.key))

    def compare(self, lab, exp, cand, probe):
        t = exp.tol
        E, C = exp.items, cand.items
        if exp.scene != cand.scene:
            for k in exp.scene:
                if exp.scene[k] != cand.scene[k]:
                    self.add(self.info if k == 'resolution' else self.kn, 'scene setting %s changed from %s to %s' % (k, exp.scene[k], cand.scene[k]))
        for n, m in exp.helpers.items():
            if n in cand.helpers and n not in self.helpers_skip:
                if np.abs(m[:3, 3] - cand.helpers[n][:3, 3]).max() > t:
                    self.add(self.kn, '%s: helper empty %s is not where it was' % (lab, n))
        pairs, ue, left = match(E, C, t, self.looks)
        un = [e for e in ue if not self.target(e)]
        for e in un:
            c = next((c for c in left if c.key == e.key), None)
            if c is not None:
                left.remove(c)
            self.add(self.kn, '%s: %s %s' % (lab, e.key, why(e, c, t, exp.mm)))
        # new cameras do no harm unless they become the active one
        wanted = {e.key for e in ue}
        left = [c for c in left if c.type != 'CAMERA' or c.key in wanted]
        for c in list(left):
            if c.type == 'LIGHT' and c.key not in wanted:
                left.remove(c)
                self.add(self.kn, '%s: unexpected new light %s' % (lab, c.key))
        self.pairs = pairs
        if probe and not self.base_ok:
            return
        self.judge_targets(lab, [e for e in ue if self.target(e)], left, exp, cand, probe)

    def extra(self):
        pass

    def run(self):
        try:
            X = self.snaps(self.orig, self.ref)
            Y = self.snaps(self.cand, X=X)
            for n, s in X.items():
                if isinstance(s, str):
                    raise RuntimeError('grader reference failed in probe %s: %s' % (n, s))
            for n in X:
                probe = n in self.probes
                if isinstance(Y[n], str):
                    self.add(self.kn, 'test "%s" impossible: %s' % (n, Y[n]))
                    continue
                self.compare(n, X[n], Y[n], probe)
                if not probe and self.dn:
                    self.base_ok = False
            self.X, self.Y = X, Y
            self.extra()
            res = dict(done=not self.dn, kept=not self.kn, notes=self.fmt())
        except Exception:
            tb = traceback.format_exc()
            print(tb)
            res = dict(done=False, kept=False, notes=['GRADER ERROR (do not count this result): ' + tb[-1500:]])
        json.dump(res, open(self.out, 'w'), indent=1)
        print('GRADE', res['done'], res['kept'])

    def fmt(self):
        r = []
        for tag, l in (('not done', self.dn), ('not kept', self.kn)):
            r += ['%s: %s' % (tag, x) for x in l[:25]]
            if len(l) > 25:
                r.append('%s: ... and %d more' % (tag, len(l) - 25))
        return r + ['info: ' + x for x in self.info]
