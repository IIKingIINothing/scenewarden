import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=100); bl = coll('Bldg'); pr = coll('Process'); pp = coll('piping'); hp = coll('_cutters'); ms = coll('misc')
hall(bl, 14, 9, 6)
ss, glass, dark, yel, blue, grey = mat('SS316', (.62, .63, .65), .3, 1), mat('sight glass', (.3, .5, .5), .05), mat('gasket black', (.02, .02, .02)), mat('safety yellow', (.75, .5, .03)), mat('pipe blue', (.05, .2, .5)), mat('conc', (.4, .4, .38), .9)
flange = ring('sg flange', .22, .035, 32, 8, rot=(rad(90), 0, 0)); pane = cyl('sg pane', .21, .03, 32, base=False, rot=(rad(90), 0, 0)); bolt = cyl('M12 hex', .018, .05, 6, base=False, rot=(rad(90), 0, 0))
nb = 0
for i, x in enumerate((-4, 0, 4)):
    n = f'R{i+1}'
    v = put(f'vessel_{n}', tube(f'shell_{n}', 1, .06, 3, 64), pr, (x, 1, .8), m=ss)
    c = put(f'Cylinder.{14+i:03}', cyl(f'cut_{n}', .19, .6, 32, base=False, rot=(rad(90), 0, 0)), hp, (x, 0, 1.9)); c.display_type = 'WIRE'; c.hide_render = True
    b = v.modifiers.new('Boolean', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = c; b.solver = 'EXACT'
    put(f'dome_{n}', ball(f'dome_{n}', 1.02, 32, sc=(1, 1, .35)), pr, (x, 1, 3.8), m=ss); put(f'bottom_{n}', cyl(f'cone_{n}', .15, .5, 32, r2=1), pr, (x, 1, .3), m=ss)
    many('leg' + n, box('vleg', .1, .1, .9), pr, [(x + a, 1 + b_, 0) for a in (-.75, .75) for b_ in (-.75, .75)], yel)
    fl = put(f'sightglass_flange_{n}', flange, pr, (x, -.03, 1.9), m=ss); put(f'sightglass_pane_{n}', pane, pr, (x, -.03, 1.9), m=glass)
    for k in range(8):
        a = math.tau * k / 8; put('bolt' + (f'.{nb:03}' if nb else ''), bolt, pr, (x + .22 * math.cos(a), -.08, 1.9 + .22 * math.sin(a)), m=dark); nb += 1
    put(f'agitator_{n}', merge('ag', cyl('a', .18, .5, 20), cyl('b', .04, 3.1, 10, off=(0, 0, -1.5))), pr, (x, 1, 4.1), m=blue)
    put(f'feed_{n}', cyl('feed', .06, 1.4, 12), pp, (x + .5, 1.2, 4), m=blue)
put('header_main', cyl('hdr', .1, 11, 16, base=False, rot=(0, rad(90), 0)), pp, (0, 1.2, 5.4), m=blue)
many('drum', drum('drum200'), ms, [(-6, -3, 0), (-5.3, -3.1, 0), (6, 3, 0)], blue); put('plinth', box('plinth', 12, 3, .02), bl, (0, 1, 0), m=grey)
text('tag R1', 'R1', ms, (-4, -.03, 3.2), .3, m=dark); text('tag R2', 'R2', ms, (0, -.03, 3.2), .3, m=dark); text('tag R3', 'R3', ms, (4, -.03, 3.2), .3, m=dark)
for i, x in enumerate((-4, 0, 4)): lamp(f'Hibay.{i:03}', bl, (x, -2, 5.6), 400, 'AREA')
cam(bl, (5, -11, 4), (0, 0, 2)); finish()
