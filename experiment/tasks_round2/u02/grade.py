import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
S = ['Shutter', 'ShutterMotor'] + [f'ShutterRib_{i}' for i in range(1, 6)]
def info(v):
    d = bpy.data.objects; q = d['Shutter'].matrix_world; dg = bpy.context.evaluated_depsgraph_get()
    m = d['Dome'].evaluated_get(dg).matrix_world; x = m.to_3x3() @ Vector((1, 0, 0))
    return tuple(x), (m.inverted() @ d['Shutter'].evaluated_get(dg).matrix_world.translation).x
def expect(v, o, inf):
    x, d = Vector(inf[0]), inf[1]
    ks = [1.5] if d < 1e-4 or d > 1.599 and not v.probe else np.arange(1.0, 1.9, .02)
    return {k: [o[k].shift(x * (d * (f - 1))) for f in ks] for k in S}
def seq(val):
    def f():
        o = bpy.data.objects['Console']; o.animation_data_clear(); o['sequence'] = val; o.update_tag()
    return f
run([V(f'frame {f}', f) for f in (1, 40, 60, 80, 96, 120, 150)] + [V('console sequence at 0.5', 1, seq(.5)), V('console sequence at 1', 1, seq(1.))], expect, 25, info=info)
