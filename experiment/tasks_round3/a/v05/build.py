import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=150); d = coll('Dry dock'); h = coll('Hull'); u = coll('UAV'); y = coll('yard stuff')
conc, hullr, hullb, wh, org, bk, yel = mat('dock concrete', (.38, .37, .35), .95), mat('antifoul red', (.35, .04, .03), .7), mat('topsides', (.03, .07, .16), .4), mat('uav white', (.85, .85, .85), .3), mat('uav orange', (.9, .3, .02)), mat('carbon', (.02, .02, .02)), mat('yard yellow', (.8, .55, .03))
hall(d, 40, 24, 9, (.3, .3, .29), (.36, .35, .33), ('dock floor', 'dock wall N', 'dock head'))
many('keel_block', box('kb', 1, 1.6, 1.2), d, [(x, 4, 0) for x in range(-12, 13, 4)], conc)
put('hull_lower', merge('hl', box('a', 28, 6, 3, (0, 0, 1.5)), cyl('b', 3, 3, 24, off=(14, 0, 1.5)), cyl('c', 3, 3, 24, off=(-14, 0, 1.5))), h, (0, 4, 1.2), m=hullr)
put('hull_upper', merge('hu', box('a', 28, 6.4, 3, (0, 0, 1.5)), cyl('b', 3.2, 3, 24, off=(14, 0, 1.5)), cyl('c', 3.2, 3, 24, off=(-14, 0, 1.5))), h, (0, 4, 4.2), m=hullb)
put('superstructure', box('ss', 6, 5, 3.5), h, (-8, 4, 7.2), m=wh); put('funnel', cyl('fn', .8, 2.2, 20), h, (-9.5, 4, 10.7), m=hullr)
many('fender', ring('fender', .45, .15, 20, 8, rot=(rad(90), 0, 0)), h, [(x, .68, 5.5) for x in (-9, -3, 3, 9)], bk)
body = put('uav_body', merge('ub', box('a', .5, .36, .14, base=False), box('b', 1.3, .05, .04, base=False, rot=(0, 0, rad(45))), box('c', 1.3, .05, .04, base=False, rot=(0, 0, rad(-45)))), u, m=wh)
prop = box('prop', .42, .04, .008, base=False); mo = cyl('uav motor', .04, .1, 12)
for i, (a, b) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
    n = f'.{i:03}' if i else ''; put('motor' + n, mo, u, (.45 * a, .45 * b, 0), parent=body, m=org)
    p = put('prop' + n, prop, u, (.45 * a, .45 * b, .11), parent=body, m=bk); key(p, 'rotation_euler', {1: 0, 150: 97 * (1 if a * b > 0 else -1)}, 2, 'LINEAR')
put('gimbal', ball('gimbal', .08, 12), u, (0, .2, -.12), parent=body, m=bk)
put('uav_skids', merge('sk', box('a', .5, .02, .02, (0, .2, -.2)), box('b', .5, .02, .02, (0, -.2, -.2)), box('c', .02, .4, .02, (0, 0, -.17))), u, parent=body, m=org)
def pas(name, kf):
    for f, v in kf.items(): body.location = v[:3]; body.rotation_euler = (0, 0, v[3]); body.keyframe_insert('location', frame=f); body.keyframe_insert('rotation_euler', frame=f)
    a = body.animation_data.action; a.name = name; a.use_fake_user = True; body.animation_data.action = None; return a
a1 = pas('uav_pass_01', {1: (-13, -1.5, 3.2, 0), 25: (-4, -1.2, 3.2, 0), 60: (12, -1.6, 3.6, .3)})
a2 = pas('uav_pass_02', {75: (12, -1.6, 3.6, 3), 110: (2, -1.3, 4.4, 3.1), 140: (-13, -1.5, 4.4, 3.2)})
nla(body, a1, 1, 'pass_01').extrapolation = 'HOLD'; nla(body, a2, 75, 'pass_02').extrapolation = 'HOLD_FORWARD'
many('stillage', box('stl', 1.6, 1, .8), y, [(-15, -7, 0), (-13, -7.2, 0), (-13, -7.2, .8), (10, -8, 0)], yel); many('drum', drum('drum'), y, [(14, -7, 0), (14.7, -7, 0), (14.3, -7.7, 0)], hullb)
put('site office', box('so', 5, 2.4, 2.5), y, (3, -9.5, 0), m=wh); many('bollard', cyl('bol', .25, .8, 14), y, [(x, -4.5, 0) for x in (-16, -6, 6, 16)], yel)
lamp('Sun', d, (0, -8, 20), 3, 'SUN', rot=(rad(40), 0, 0)); cam(d, (10, -24, 9), (0, 2, 3)); finish()
