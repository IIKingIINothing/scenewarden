import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v):
    f = lambda n: [n] + [o.name for o in bpy.data.objects[n].children_recursive]
    return sum((f('car_L2' + c) for c in 'abc'), []), f('trailer')
def expect(v, it, inf):
    e = {k: [it[k].shift((0, 3, 0))] for k in inf[0]}; e.update({k: 'gone' for k in inf[1]}); e['van_yellow'] = [recol(it['van_yellow'], (.9, .9, .9), .01)]; return e
run([V('frame 1', 1), V('frame 50', 50)], expect, 10, info=info)
