import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
WALLS = ('front_wall', 'front_wall_lining')
def info(v):
    D = bpy.data.objects; c = [D['Cylinder.004'], D['Cylinder.011']]
    for o in c: o.location.z += .45
    bpy.context.view_layer.update(); r = state()[0]
    for o in c: o.location.z -= .45
    bpy.context.view_layer.update(); return {k: r[k] for k in WALLS}
def expect(v, it, inf):
    e = {k: [it[k].shift((0, 0, .45))] for k in pre(it, 'rose_')}
    e.update({k: [inf[k]] for k in WALLS}); return e
run([V('now', 1)], expect, 8, info=info, tol=.006)
