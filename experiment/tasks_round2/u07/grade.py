import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, o, inf):
    a = o['Envelope_Red']; h = a.hi[2] - a.lo[2]; full = v.frame >= 80 and not v.probe
    fs = [1.2] if full else np.arange(1.04, 1.4, .005)   # partly inflated: how much taller is open
    t = max(.06, .012 * h) + (0 if full else .003 * h)
    def env(x):
        lo, hi = a.lo.copy(), a.hi.copy()
        return same_mats(x.mats, a.mats) and np.abs(x.lo - lo).max() < t and np.abs(x.hi[:2] - hi[:2]).max() < (t if full else .4) and any(abs(x.hi[2] - (lo[2] + h * f)) < t for f in fs) and .95 * a.area < x.area < 1.5 * a.area
    return {'Envelope_Red': [env], 'Pennant_Red': [o['Pennant_Red'].shift((0, 0, h * (f - 1))) for f in fs]}
def fan(p):
    def f():
        o = bpy.data.objects['InflationFan']; o.animation_data_clear(); o['pressure'] = p; o.update_tag()
    return f
run([V(f'frame {f}', f) for f in (1, 40, 60, 80, 120, 180, 230)] + [V('fan pressure 0.6', 1, fan(.6)), V('fan pressure 0.3 late', 200, fan(.3)), V('red balloon pushed', 120, shove_rel('Drift_Red', (1.5, 0, 0)))], expect, 60)
