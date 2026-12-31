import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=50); r = coll('Garage'); bs = coll('Fleet'); ms = coll('loose items')
hall(r, 34, 20, 6.5, (.27, .28, .28), (.5, .52, .5), ('slab', 'N_wall', 'W_wall'))
gls, tyr, wh, yel, grn, red, blu, pil, st = mat('bus glass', (.03, .05, .06), .05), mat('tyre', (.02, .02, .02), .9), mat('sign led', (.95, .5, .05), emit=2), mat('bay yellow', (.8, .6, .04)), mat('livery green', (.03, .3, .1), .3), mat('livery red', (.55, .03, .03), .3), mat('livery blue', (.03, .1, .4), .3), mat('concrete pillar', (.45, .45, .43), .9), mat('jack steel', (.4, .4, .42), .4, .8)
for i in range(7): put(f'bay_line{i}', box('bl', .12, 12, .006), r, (-12 + 4 * i, 2, 0), m=yel)
pl = [put(f'pillar_{i+1}', box('pil', .5, .5, 6.5), r, (-10 + 4 * i, 9.4, 0), m=mat(f'pillar paint {i+1}', (.45, .45, .43), .9)) for i in range(6)]
wh_ = cyl('wheel', .48, .3, 20, base=False, rot=(0, rad(90), 0)); body = box('busbody', 2.5, 11, 2.6, (0, 0, 1.75)); win = box('win', 2.54, 9.4, .85, (0, .2, 2.2)); ws = box('ws', 2.2, .06, 1.2, (0, -5.5, 2)); nb = 0
for no, bay, m, dest in ((7, 0, blu, 'AIRPORT'), (12, 1, grn, 'HARBOUR'), (3, 3, blu, 'CENTRAL'), (15, 4, red, 'UNIVERSITY'), (9, 5, blu, 'NORTH END')):
    b = put(f'bus_{no}', body.copy(), bs, (-10 + 4 * bay, 1.5, 0), m=m); put(f'bus_{no}_windows', win, bs, parent=b, m=gls); put(f'bus_{no}_windscreen', ws, bs, parent=b, m=gls)
    for x in (-1.12, 1.12):
        for y in (-3.4, 3): put('wheel' + (f'.{nb:03}' if nb else ''), wh_, bs, (x, y, .48), parent=b, m=tyr); nb += 1
    text(f'bus_{no}_dest', f'{no} {dest}', bs, (0, -5.53, 2.72), .24, m=wh, parent=b)
ty = ring('spare', .36, .13, 24, 8); many('spare_tyre', ty, ms, [(-2.2, -3.2, .13), (-1.4, -3.4, .13)], tyr); many('spare_tyre_rack', ty, ms, [(15.5, 5, .13), (15.5, 5, .4), (15.5, 5, .67)], tyr)
many('jack', merge('jk', box('a', .5, .5, .06), cyl('b', .07, .6)), ms, [(14.5, 0, 0), (14.5, -1, 0)], st); many('drum', drum('oil'), ms, [(-15.5, 7, 0), (-15.5, 6.3, 0), (-14.8, 7, 0)], blu)
lamp('hall A', r, (-7, -2, 6), 700, 'AREA'); lamp('hall B', r, (7, -2, 6), 700, 'AREA'); cam(r, (12, -21, 9), (0, 1, 1.5)); finish()
