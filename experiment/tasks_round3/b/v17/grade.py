import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def pose(**kw):
    def f():
        c = bpy.data.objects['BED_CONTROL']
        for k, x in kw.items(): c[k] = float(x)
        c.update_tag(); bpy.context.view_layer.update()
    return f
H = 'nurse_call_handset'
def expect(v, it, inf): return {k: [it[k]] for k in (H, 'siderail_A')}
def new(v, it, inf): return {'mirrored handset': [it[H].moved(Matrix.Scale(-1, 4, (1, 0, 0)))]}
def info(v): return None
run([V('now', 1), V('bed raised', 1, pose(height_cm=35)), V('backrest up', 1, pose(backrest_deg=65)), V('flat', 1, pose(height_cm=0, backrest_deg=0, knee_deg=0))], expect, 2, new=new, tol=.004)
