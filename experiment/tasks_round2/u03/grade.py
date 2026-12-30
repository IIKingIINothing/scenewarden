import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
# original rig tells where the stick points at each frame
def info(v):
    o = bpy.data.objects['Rig_Digger_1']; m = o.matrix_world; b = o.pose.bones['stick']
    h, t = m @ b.head, m @ b.tail; x = (m.to_3x3() @ b.matrix.to_3x3()) @ Vector((1, 0, 0))
    return tuple(h), tuple(t), tuple(x)
B = ['Bucket_1'] + [f'Tooth_1{i}' for i in range(1, 6)]
def expect(v, o, inf):
    h, t, x = map(Vector, inf); d = (t - h).normalized(); e = {k: [o[k].shift(d * .6)] for k in B}
    y = np.array(d); H = np.array(h); st = o['Stick_1']; s = (st.T - H) @ y; L = s.max()
    def st_(f): return Item('Stick_1', st.T + f(s)[..., None] * y, st.mats, st.base)
    # stretched evenly, or only its far end pulled out (any amount of the beam may stretch)
    e['Stick_1'] = [st_(lambda q: q * .6 / L), st_(lambda q: np.where(q > L / 2, .6, 0.)), st_(lambda q: np.clip((q - .01) / L, 0, 1) * .6)]
    return e
run([V(f'frame {f}', f) for f in (1, 20, 30, 45, 60, 90, 105)] + [V('digger 1 driven forward', 40, shove('Rig_Digger_1', (0, 1.5, 0))), V('digger 2 driven off', 1, shove('Rig_Digger_2', (-1, 1, 0)))], expect, 40, info=info)
