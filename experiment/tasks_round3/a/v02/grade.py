import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): return [o.name for o in bpy.data.objects if o.name.startswith('bolt') and abs(o.location.x) < .5]
def shell(old, tol):
    def f(y):
        if np.abs(y.lo - old.lo).max() > tol or np.abs(y.hi - old.hi).max() > tol or abs(y.area - old.area) > .01 * old.area or not same_mats(y.mats, old.mats): return False
        for a in np.arange(.13, 6.3, .7):
            for r, cz, want in ((.03, 2.4, 0), (.10, 2.4, 0), (.17, 2.4, 0), (.21, 2.4, 2), (.03, 1.9, 2), (.10, 1.9, 2), (.17, 1.9, 2)):
                if hits(y.T, (r * math.cos(a), -1, cz + r * math.sin(a)), (0, 1, 0), 1.5) != want: return False
        return True
    return f
def expect(v, it, inf):
    e = {k: [it[k].shift((0, 0, .5))] for k in inf + ['sightglass_flange_R2', 'sightglass_pane_R2']}
    e['vessel_R2'] = [shell(it['vessel_R2'], .01)]; return e
run([V('frame 1', 1), V('frame 100', 100)], expect, 10, info=info)
