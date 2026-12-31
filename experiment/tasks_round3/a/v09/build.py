import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=50); r = coll('Weld shop'); g = coll('gas'); w = coll('welding'); ms = coll('stuff')
hall(r, 12, 8, 4.5, (.28, .29, .28), (.55, .56, .52))
st, mar, capm, gal, bl, org, bk, wd = mat('steel', (.5, .5, .52), .4, .9), mat('bottle maroon', (.25, .02, .03), .4), mat('valve cap grey', (.45, .45, .45), .5), mat('galv rack', (.6, .62, .64), .5, .7), mat('welder blue', (.03, .12, .45)), mat('curtain orange', (.75, .2, .02)), mat('hose black', (.02, .02, .02)), mat('pallet wood', (.45, .32, .18), .9)
put('bottle_rack', merge('rk', box('a', 1.7, .4, .06, (.6, 0, .03)), box('b', 1.7, .04, .06, (.6, .2, .5)), box('c', 1.7, .04, .06, (.6, .2, 1.1)), *[box('p', .05, .05, 1.3, (x, .2, .65)) for x in (-.22, 1.42)]), g, (1, 3.6, 0), m=gal)
bb = merge('bottle', cyl('a', .115, 1.25, 24), cyl('b', .115, .15, 24, r2=.04, off=(0, 0, 1.325))); cp = cyl('cap', .045, .16, 16)
for i in range(3):
    n = f'.{i:03}' if i else ''; o = put('gas bottle' + n, bb, g, (1 + .4 * i, 3.62, .06), m=mar); put('valve cap' + n, cp, g, (0, 0, 1.4), parent=o, m=capm)
for i, x in enumerate((-4, -1)):
    n = f'.{i:03}' if i else ''
    put('weld_table' + n, merge('wt', box('a', 1.6, .9, .06, (0, 0, .85)), *[box('l', .08, .08, .82, (a, b, .41)) for a in (-.7, .7) for b in (-.35, .35)]), w, (x, 1.5, 0), m=st)
    put('MIG welder' + n, merge('mig', box('a', .35, .75, .6, (0, 0, .5)), cyl('b', .1, .06, 14, off=(0, .3, .12), rot=(0, rad(90), 0)), cyl('c', .1, .06, 14, off=(0, -.3, .12), rot=(0, rad(90), 0))), w, (x + 1.2, 1.5, 0), m=bl)
    put('torch lead' + n, curve('lead', [(x + 1.2, 1.1, .6), (x + 1, .9, .1), (x + .5, .8, .05), (x + .3, 1.2, .95)], bevel=.015, kind='NURBS'), w, m=bk); put('curtain' + n, box('cur', 2.4, .03, 1.8), w, (x, 2.7, .2), m=org)
    many('clamp' + 'AB'[i], box('cl', .06, .2, .12), w, [(x - .5, 1.3, .88), (x - .3, 1.4, .88), (x + .4, 1.6, .88)], st)
many('beam stock', merge('ib', box('a', 3, .1, .01), box('b', 3, .01, .16, (0, 0, .08)), box('c', 3, .1, .01, (0, 0, .16))), ms, [(3.5, -1.5 + .16 * i, .1) for i in range(5)], st); many('dunnage', box('dn', .1, 1, .1), ms, [(2.4, -1.2, 0), (4.6, -1.2, 0)], wd)
many('pallet', pallet('pal'), ms, [(-5, -2.5, 0), (-5, -2.5, .145), (-3.5, -2.7, 0)], wd); many('offcut bin', box('ob', .8, .6, .7), ms, [(-1, -2.8, 0), (0, -2.8, 0)], bl)
many('grinder', cyl('gr', .04, .3, 12, rot=(0, rad(90), 0)), ms, [(-4.1, 1.7, .93), (-.9, 1.7, .93)], bk); put('extractor', cyl('ext', .2, 5, 18, base=False, rot=(0, rad(90), 0)), r, (-2.5, 2, 3.8), m=gal)
text('sign_gas', 'GAS STORE', r, (1.6, 3.98, 2.2), .22, m=bk); lamp('bay1', r, (-3, 0, 4.2), 250, 'AREA'); lamp('bay2', r, (3, 0, 4.2), 250, 'AREA'); cam(r, (5, -7, 3), (0, 1.5, 1)); finish()
