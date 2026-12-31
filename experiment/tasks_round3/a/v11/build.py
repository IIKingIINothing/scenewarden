import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=50); r = coll('Hall'); o1 = coll('Orchestra'); pn = coll('percussion'); lt = coll('lights')
hall(r, 14, 10, 6, (.3, .18, .09), (.5, .42, .32), ('stage boards', 'rear panel', 'side panel'))
bk, chr_, wood, brass, car, sk, red = mat('seat black', (.02, .02, .02)), mat('stand grey', (.3, .3, .32), .4, .7), mat('maple', (.5, .3, .14), .4), mat('brass', (.75, .55, .15), .2, 1), mat('podium carpet', (.3, .28, .26), 1), mat('drum skin', (.85, .83, .78)), mat('shell red', (.45, .02, .03), .3)
seat = merge('chair', box('a', .44, .42, .05, (0, 0, .43)), box('b', .42, .04, .4, (0, .2, .7)), *[box('l', .03, .03, .43, (x, y, .215)) for x in (-.19, .19) for y in (-.18, .18)])
base = merge('stand', cyl('a', .22, .02, 12), cyl('b', .012, 1.05, 8), box('c', .5, .02, .34, (0, .05, 1.15), rot=(rad(-20), 0, 0)))
for i, x in enumerate((-3.2, -2.35, -.9, .3, 1.15, 3.2)):
    n = f'.{i:03}' if i else ''; put('chair_front' + n, seat, o1, (x, -.6, 0), m=bk); put('stand_front' + n, base, o1, (x, -1.35, 0), m=chr_)
for i, x in enumerate((-2.8, -1.4, 0, 1.4, 2.8)):
    n = f'.{i:03}' if i else ''; put('riser' + n, box('riser', 1.38, 1.8, .3), r, (x, 1.6, 0), m=wood); put('chair_back' + n, seat, o1, (x, 1.8, .3), m=bk); put('stand_back' + n, base, o1, (x, 1.05, .3), m=chr_)
put('podium', box('pod', 1.1, 1.1, .25), r, (0, -3.2, 0), m=wood); put('podium_top', box('podt', 1.06, 1.06, .02), r, (0, -3.2, .25), m=car); put('conductor_stand', base.copy(), o1, (0, -2.5, 0), m=wood)
for i, (x, R) in enumerate(((-2.2, .38), (-1.3, .42), (-.3, .46))): put(f'timpani_{i+1}', cyl('timp', R * .6, .7, 28, r2=R), pn, (x, 3.6, 0), m=brass); put(f'timp_skin_{i+1}', cyl('sk', R, .03, 28), pn, (x, 3.6, .7), m=sk)
put('bass_drum', cyl('bd', .5, .45, 28, base=False, rot=(rad(90), 0, 0)), pn, (1.2, 3.6, .6), m=red); put('gong', cyl('gong', .45, .03, 28, base=False, rot=(rad(90), 0, 0)), pn, (2.6, 3.7, 1.1), m=brass); put('gong_frame', merge('gf', box('a', .05, .05, 1.8, (-.6, 0, .9)), box('b', .05, .05, 1.8, (.6, 0, .9)), box('c', 1.25, .05, .05, (0, 0, 1.8))), pn, (2.6, 3.7, 0), m=bk)
many('acoustic_panel', box('ap', 2, .08, 2.2), r, [(x, 4.8, 2.2) for x in (-4.8, -2.4, 0, 2.4, 4.8)], wood); put('piano', merge('pno', box('a', 1.5, 2, .35, (0, 0, .85)), *[cyl('l', .06, .7, off=(x, y, .35)) for x, y in ((-.6, -.8), (.6, -.8), (0, .8))]), o1, (-5.4, 0, 0), m=bk)
lamp('wash L', lt, (-3, -3, 5.5), 300, 'AREA'); lamp('wash R', lt, (3, -3, 5.5), 300, 'AREA'); cam(r, (6, -9, 4.5), (0, 0, .8)); finish()
