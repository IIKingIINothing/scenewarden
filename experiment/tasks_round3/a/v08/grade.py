import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): return [o.name for o in bpy.data.collections['FumeHood_02'].objects]
def expect(v, it, inf): return {k: [it[k].shift((0, 0, .15))] for k in inf}
def sl(n, a):
    def f(): o = bpy.data.objects[f'CTRL_hood_{n:02}']; o['sash_open'] = a; o.update_tag()
    return f
run([V('frame 1', 1), V('sash half', 1, sl(2, .5), True), V('sash 80%', 1, sl(2, .8), True), V('sash open', 1, sl(2, 1.), True), V('sash 3 open', 1, sl(3, 1.), True), V('frame 60', 60)], expect, 5, info=info, tol=.003)
