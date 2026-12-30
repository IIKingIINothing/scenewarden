import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start()
R = coll('Room'); T = coll('Reading tables'); K = coll('Bookcases'); F = coll('Furniture'); L = coll('Lights')
oak = mat('Oak', (.35, .2, .09), .5); wal = mat('Walnut', (.14, .07, .035), .4); car = mat('Carpet', (.2, .05, .05), 1); wl = mat('Wall cream', (.8, .75, .62), .9); brs = mat('Brass', (.7, .5, .2), .25, 1); gls = mat('Window glass', (.5, .65, .75), .05)
put('Floor', box('Floor', 14, 10, .1, (0, 0, -.05)), R, m=oak); put('Carpet', box('Carpet', 9, 6, .02), R, (0, 0, 0), m=car)
put('WindowWall', box('WindowWall', .2, 10, 4), R, (7.1, 0, 0), m=wl); put('BackWall', box('BackWall', 14, .2, 4), R, (0, 5.1, 0), m=wl); put('DoorWall', box('DoorWall', .2, 10, 4), R, (-7.1, 0, 0), m=wl)
for i in range(4): 
    w = put(f'Window_{i+1}', box('WindowPane', .06, 1.4, 2.4), R, (6.97, -3.6 + 2.4 * i, 1), m=gls); put(f'WindowBar_{i+1}', box('WindowBar', .08, .05, 2.4), R, (-.01, 0, 0), m=wl, parent=w)
def chair(name, x, y, rz, rx=0., z=0., c=T):
    o = put(name, merge('Chair', box('a', .45, .45, .04, (0, 0, .45)), box('b', .45, .04, .5, (0, .21, .72)), *[box('l', .04, .04, .44, (.2 * i, .2 * j, .22)) for i in (-1, 1) for j in (-1, 1)]), c, (x, y, z), (rx, 0, rz), wal)
    put(name + '_Cushion', box('Cushion', .4, .38, .05), c, (0, -.02, .47), m=car, parent=o); return o
for t in range(3):
    y = -2 + 2 * t; tb = put(f'Table_{t+1}', merge('Table', box('a', 3, .9, .05, (0, 0, .74)), *[box('l', .08, .08, .72, (1.4 * i, .38 * j, .36)) for i in (-1, 1) for j in (-1, 1)]), T, (-1.2, y, .02), m=oak)
    for k in (-1, 1):
        lb = put(f'TableLamp_{t+1}{"ab"[k>0]}', cyl('LampBase', .09, .4, 16, .02), T, (.8 * k, 0, .765), m=brs, parent=tb)
        put(f'TableLampShade_{t+1}{"ab"[k>0]}', cyl('Shade', .16, .16, 20, .09), T, (0, 0, .36), m=mat(f'Lamp shade {t+1}{"ab"[k>0]}', (.75, .62, .35), .8), parent=lb)
        chair(f'Chair_{t+1}{"ab"[k>0]}', -1.2 + .8 * k, y - .75, rad(180) + random.uniform(-.1, .1), z=.02)
ch = chair('Chair_7', 2.3, -2.9, .7, rad(-90), .24, F)
cols = [mat(f'Book cloth {i+1}', c, .8) for i, c in enumerate(((.3, .04, .04), (.04, .12, .06), (.05, .07, .2), (.35, .25, .1), (.1, .08, .07)))]
for b in range(5):
    bc = put(f'Bookcase_{b+1}', merge('Bookcase', box('a', 1.6, .03, 2.4, (0, .17, 1.2)), box('l', .04, .35, 2.4, (-.8, 0, 1.2)), box('r', .04, .35, 2.4, (.8, 0, 1.2)), *[box('s', 1.6, .35, .03, (0, 0, .1 + .57 * i)) for i in range(5)]), K, (-5 + 2 * b, 4.75, 0), m=wal)
    for sh in range(4):
        for q in range(5): h = random.uniform(.24, .4); put(f'Books_{b+1}{sh+1}{q+1}', box('Books', .26, .22, h), K, (-.6 + .3 * q, -.02, .115 + .57 * sh), m=random.choice(cols), parent=bc)
desk = put('LibrarianDesk', merge('Desk', box('a', 1.8, .8, .05, (0, 0, .76)), box('b', .5, .7, .72, (.6, 0, .37)), box('c', .5, .7, .72, (-.6, 0, .37))), F, (4.6, 2.2, 0), (0, 0, rad(-90)), wal)
lb = put('DeskLamp', cyl('LampBase', .1, .45, 16, .02), F, (-.6, .15, .785), m=brs, parent=desk); put('DeskLampShade', cyl('Shade', .18, .18, 20, .1), F, (0, 0, .4), m=mat('Desk lamp shade', (.75, .62, .35), .8), parent=lb)
lamp('DeskLampBulb', L, (0, 0, .4), 20, parent=lb)
put('Ledger', box('Ledger', .3, .42, .05), F, (.1, -.05, .785), m=cols[0], parent=desk)
cat = put('CardCatalogue', box('CardCatalogue', .5, 1.4, 1.2), F, (4.4, -1.6, 0), m=oak)
for i in range(4):
    for j in range(4): 
        d = put(f'CardDrawer_{i+1}{j+1}', box('CardDrawer', .02, .3, .24, base=False), F, (-.26, -.51 + .34 * i, .2 + .27 * j), m=wal, parent=cat)
        put(f'CardDrawerPull_{i+1}{j+1}', ball('Pull', .02, 8), F, (-.02, 0, 0), m=brs, parent=d)
gs = put('GlobeStand', cyl('GlobeStand', .22, .8, 16, .04), F, (3, 3.9, 0), m=wal); gb = put('Globe', ball('Globe', .32, 24), F, (0, 0, 1.1), (rad(23), 0, 0), cols[2], gs)
c = gb.constraints.new('LIMIT_ROTATION'); c.use_limit_z = True; c.min_z, c.max_z = -3.2, 3.2; c.owner_space = 'LOCAL'
for i in range(3):
    p = put(f'Pendant_{i+1}', ball('Pendant', .22, 16), L, (-1.2, -2 + 2 * i, 2.9), m=wl); lamp(f'PendantLight_{i+1}', L, (0, 0, -.3), 120, parent=p)
cam(L, (-5.5, -7.5, 3.2), (1, 1, .8), 28); finish()
