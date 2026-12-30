import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
DISH = ('MainDish', 'FeedHorn', 'FeedStrut_1', 'FeedStrut_2', 'FeedStrut_3')
def expect(v, o, inf):
    f = v.frame; z = inf[0]; e = {k: None for k in DISH}; early = {90: [0], 105: [0], 84: np.arange(.06, 3.2, .02), 55: np.arange(2.5, 9.5, .04), 30: np.arange(7.5, 11.95, .04)}.get(f)
    if early is not None:
        for k in o:
            if k.startswith('Crew'): e[k] = [o[k].shift((0, 0, q - z)) for q in early]
    return e
def custom(v, o, c, extras, tol, inf):
    d, k = [], []; miss = [n for n in DISH if n not in c]
    if miss: return d, [f'dish part {n} missing' for n in miss], extras
    D, H = c['MainDish'], c['FeedHorn']; piv = Vector(inf[1]); bad = d if not v.probe else k
    for n in DISH:
        if abs((Vector(c[n].c) - piv).length - (Vector(o[n].c) - piv).length) > .05 or abs(c[n].area / o[n].area - 1) > .03 or not same_mats(c[n].mats, o[n].mats): k.append(f'{n} moved off its mount or changed')
        if abs((Vector(c[n].c) - Vector(D.c)).length - (Vector(o[n].c) - Vector(o['MainDish'].c)).length) > .05: k.append(f'{n} came apart from the dish')
    if not v.probe:
        ax = Vector(H.c) - Vector(D.c); a = math.degrees(ax.angle(Vector(o['RelaySat'].c) - Vector(D.c)))
        if a > 2.5: d.append(f'dish points {a:.1f} degrees away from the relay satellite')
    return d, k, extras
def info(v):
    dg = bpy.context.evaluated_depsgraph_get(); E = lambda n: bpy.data.objects[n].evaluated_get(dg)
    return E('CrewCapsule').location.z, tuple(E('MainDish').matrix_world.translation)
run([V(f'frame {f}', f) for f in (1, 20, 30, 55, 84, 90, 105, 120, 200)] + [V('Earth moved', 150, shove('Earth', (-4, 3, 5))), V('cargo port moved', 10, shove('Port_Cargo', (.5, 0, 0))), V('crew port moved', 160, shove('Port_Crew', (.5, 0, 0)))], expect, 34, custom, info)
