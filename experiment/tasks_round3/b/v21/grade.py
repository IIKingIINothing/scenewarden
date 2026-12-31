import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def info(v):
    o = bpy.data.objects['duck_big']; K = o.data.shape_keys.key_blocks; tip = [x.index for x in o.data.vertices if x.co.y < -1.3]; assert len(tip) == 4
    def mv(d):
        for k in K:
            for i in tip: k.data[i].co.y += d
        o.data.shape_keys.update_tag(); o.data.update_tag(); bpy.context.view_layer.update()
    mv(-.15); a = state()[0]['duck_big']; mv(.15); return a
def expect(v, it, inf):
    # long taper from the face, or the old beak with a straight piece added in front: only bounds, tip and the rest of the duck count
    def ok(x, o=it['duck_big'], w=inf):
        if np.abs(x.lo - w.lo).max() > .004 or np.abs(x.hi - w.hi).max() > .004 or not same_mats(o.mats, x.mats) or abs(x.area - w.area) > .1: return False
        from mathutils import Euler
        R = np.array(Euler((0, 0, math.radians(28))).to_matrix()); p = np.array((.6, -.4, 0))
        def cut(i):
            orange = np.array([np.abs(b - np.array((.95, .35, .03))).max() < .01 for b in i.base]); L = (i.T - p) @ R
            return Item('rest', L[~orange], {}, i.base[~orange]), Item('beak', L[orange], {}, i.base[orange])
        (r1, b1), (r2, b2) = cut(w), cut(x)
        if not same(r1, r2, .003, False) or np.abs(b1.lo - b2.lo).max() > .004 or np.abs(b1.hi - b2.hi).max() > .004: return False
        end = lambda b: b.T.reshape(-1, 3)[b.T.reshape(-1, 3)[:, 1] < b.lo[1] + .003]
        return np.abs(end(b1).min(0) - end(b2).min(0)).max() < .004 and np.abs(end(b1).max(0) - end(b2).max(0)).max() < .004
    return {'duck_big': [ok]}
run([V(f'frame {f}', f) for f in (1, 28, 35, 44, 75, 110)], expect, 5, info=info, tol=.005)
