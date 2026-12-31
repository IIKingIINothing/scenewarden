import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): return [o.name for o in bpy.data.objects['batten_3'].children_recursive]
def low(T): T[..., 2] = np.where(T[..., 2] < 7, T[..., 2] - 1.2, T[..., 2]); return T
def expect(v, it, inf):
    e = {k: [it[k].shift((0, 0, -1.2))] for k in inf + ['batten_3']}
    e.update({f'rope.{i:03}': [edited(it[f'rope.{i:03}'], low)] for i in (6, 7, 8)}); return e
run([V('frame 1', 1), V('frame 100', 100)], expect, 10, info=info)
