import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=60); r = coll('Prep room'); ct = coll('controls'); m1 = coll('bits')
hall(r, 9, 6, 3.4, (.4, .42, .44), (.78, .78, .75)); H = [coll(f'FumeHood_{i:02}') for i in (1, 2, 3)]
wh, gl, epx, st, bl, yel, bk = mat('hood white', (.8, .8, .78), .4), mat('sash glass', (.4, .55, .55), .05), mat('worktop', (.04, .04, .05), .3), mat('stainless', (.6, .6, .62), .3, 1), mat('trim blue', (.05, .2, .5)), mat('haz yellow', (.8, .55, .03)), mat('rubber', (.02, .02, .02))
for i, x in enumerate((-2.6, 0, 2.6)):
    c = H[i]; t = f'_{i+1:02}'; y = 2.2
    fr = put('hood_frame' + t, merge('hf', box('a', .1, .8, 2.3, (-.8, 0, 1.15)), box('b', .1, .8, 2.3, (.8, 0, 1.15)), box('c', 1.7, .06, 2.3, (0, .4, 1.15)), box('d', 1.7, .8, .1, (0, 0, 2.35))), c, (x, y, 0), m=wh)
    put('hood_header' + t, box('hh', 1.7, .06, .25), c, (0, -.42, 2.12), parent=fr, m=bl); put('hood_worktop' + t, box('wt', 1.5, .8, .05), c, (0, 0, .85), parent=fr, m=epx)
    put('hood_base' + t, box('hb', 1.5, .7, .85), c, (0, .02, 0), parent=fr, m=wh); put('baffle' + t, box('bf', 1.4, .02, 1), c, (x, y + .3, 1), m=st)
    put('airfoil' + t, box('af', 1.5, .08, .02), c, (x, y - .44, .9), m=st)
    many('tap' + t, cyl('tap', .015, .12, 10, base=False, rot=(rad(90), 0, 0)), c, [(x + a, y - .44, .75) for a in (-.5, -.3, .3, .5)], st)
    k = empty(f'CTRL_hood{t}', ct, (x + 1.05, y - .6, 1.5), size=.12, kind='CUBE'); k['sash_open'] = 0.0; k.id_properties_ui('sash_open').update(min=0., max=1., description='0 = shut, 1 = fully open')
    sa = put('sash' + t, box('sash', 1.5, .012, .72), c, (0, -.39, .9), parent=fr, m=gl); put('sash_handle' + t, box('sh', 1.4, .04, .03), c, (0, -.02, .02), parent=sa, m=st)
    drive(sa, 'location', '0.9 + 0.6 * a', 2, a=(k, '["sash_open"]'))
    q = sa.constraints.new('LIMIT_LOCATION'); q.name = 'sash stop'; q.use_min_z = q.use_max_z = True; q.min_z = .9; q.max_z = 1.5; q.owner_space = 'WORLD'
put('island', box('isl', 3, .9, .9), r, (0, -1, 0), m=wh); put('island_top', box('ist', 3.1, 1, .04), r, (0, -1, .9), m=epx)
many('beaker', cyl('bk', .05, .13, 18), m1, [(-1.2 + .25 * i, -1.1, .94) for i in range(6)], gl); many('stool', merge('stl', cyl('a', .18, .05, off=(0, 0, .6)), cyl('b', .03, .6)), m1, [(-1, -2, 0), (0, -2.1, 0), (1, -1.9, 0)], bk)
put('floor_mark', box('fm', 7.4, .05, .004), m1, (0, 1.4, 0), m=yel); put('extinguisher', cyl('ex', .08, .5), m1, (-4.3, 0, .1), m=bl); text('Text.001', 'FUME HOODS', r, (0, 2.98, 2.9), .22, m=bl)
lamp('tube 1', r, (-2, 0, 3.2), 120, 'AREA'); lamp('tube 2', r, (2, 0, 3.2), 120, 'AREA'); cam(r, (3, -5.5, 2.4), (0, 1.5, 1.2)); finish()
