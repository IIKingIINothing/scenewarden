import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): return {n: [n] + [o.name for o in bpy.data.objects[n].children_recursive] for n in ('bus_12', 'bus_15')}
def expect(v, it, inf):
    e = {k: [it[k].shift((d, 0, 0))] for n, d in (('bus_12', 12), ('bus_15', -12)) for k in inf[n]}
    e.update({'spare_tyre': 'gone', 'spare_tyre.001': 'gone', 'pillar_1': [recol(it['pillar_1'], (.8, .6, .04), .005)]}); return e
run([V('frame 1', 1), V('frame 50', 50)], expect, 10, info=info)
