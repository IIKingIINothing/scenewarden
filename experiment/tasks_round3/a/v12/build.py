import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=50); sh = coll('Ship'); cr = coll('Vehicles'); ms = coll('deck gear')
hall(sh, 14, 34, 5, (.1, .25, .16), (.75, .76, .74), ('car_deck', 'bow_bulkhead', 'port_side'))
gl, ty, yel, wh, blu, red, sil, gry, org = mat('car glass', (.03, .04, .05), .05), mat('tyre', (.02, .02, .02), .9), mat('van yellow', (.8, .55, .02), .3), mat('lane white', (.85, .85, .85)), mat('car blue', (.03, .1, .4), .3), mat('car red', (.5, .03, .03), .3), mat('car silver', (.55, .56, .58), .3, .5), mat('deckhead grey', (.5, .52, .52)), mat('lifejacket', (.9, .25, .02))
for i in range(5): put(f'lane_mark_{i}', box('lm', .1, 30, .005), sh, (-6 + 3 * i, 0, 0), m=wh)
whl = cyl('carwheel', .32, .2, 18, base=False, rot=(0, rad(90), 0)); k = 0
def veh(name, x, y, m, van=False):
    global k
    if van: b = put(name, box('van', 1.95, 5, 1.9, (0, 0, 1.25)), cr, (x, y, 0), m=m); put(name + '_glass', box('vg', 1.8, .04, .7, (0, 2.51, 1.65)), cr, parent=b, m=gl)
    else: b = put(name, merge('car', box('a', 1.75, 4.2, .6, (0, 0, .6)), box('b', 1.5, 2.1, .1, (0, -.2, 1.45))), cr, (x, y, 0), m=m); put(name + '_glass', box('cg', 1.48, 2.3, .5, (0, -.2, 1.15)), cr, parent=b, m=gl)
    for a in (-.82, .82):
        for c in (-1.35, 1.35): put('wheel' + (f'.{k:03}' if k else ''), whl, cr, (a, c, .32), parent=b, m=ty); k += 1
veh('car_L1a', -4.5, 8, sil); veh('car_L1b', -4.5, 2.5, blu); veh('van_yellow', -4.5, -4, yel, True)
veh('car_L2a', -1.5, 6, red); veh('car_L2b', -1.5, .5, sil); veh('car_L2c', -1.5, -5, blu)
veh('car_L3a', 1.5, 9, blu); veh('car_L3b', 1.5, 3.6, red); veh('car_L4a', 4.5, 9, sil)
t = put('trailer', merge('tr', box('a', 1.6, 2.4, .5, (0, 0, .7)), box('b', .08, 1.4, .08, (0, 1.8, .5))), cr, (4.5, 1, 0), m=gry)
for a in (-.9, .9): put('trailer_wheel' + ('' if a < 0 else '.001'), whl, cr, (a, 0, .32), parent=t, m=ty)
put('trailer_tarp', box('tp', 1.64, 2.44, .3, (0, 0, 1.1)), cr, parent=t, m=blu)
many('deckhead_beam', box('db', 14, .2, .3), sh, [(0, y, 4.7) for y in range(-12, 13, 6)], gry); many('locker', box('lk', .5, 1.2, 1.4), ms, [(6.6, y, 0) for y in (-8, -2, 4)], org); many('chock', box('chk', .15, .3, .15), ms, [(6.4, -10 - .4 * i, 0) for i in range(4)], yel.copy())
lamp('deck lt 1', sh, (0, -8, 4.5), 400, 'AREA'); lamp('deck lt 2', sh, (0, 6, 4.5), 400, 'AREA'); cam(sh, (9, -24, 9), (0, 0, 1)); finish()
