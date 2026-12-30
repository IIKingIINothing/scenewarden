import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start()
S = coll('Square'); T = coll('Stalls'); V_ = coll('Van'); P = coll('Produce'); L = coll('Lighting')
cob = mat('Cobbles', (.3, .29, .27), .9); wd = mat('Stall timber', (.4, .26, .13), .7); stl = mat('Galvanised', (.55, .56, .58), .35, 1); blk = mat('Tyre', (.02, .02, .02), .9); gls = mat('Van glass', (.1, .15, .18), .05); vn = mat('Van cream', (.85, .78, .6), .3); wht = mat('Lettering', (.08, .25, .12)); lit = mat('Headlamp', (1, 1, .9), emit=2); tl = mat('Tail lamp', (.6, .02, .02)); bulb = mat('Festoon bulb', (1, .8, .4), emit=6)
aw = [mat(f'Awning {n}', c, .9) for n, c in (('red', (.6, .05, .05)), ('green', (.05, .3, .12)), ('blue', (.06, .15, .45)), ('mustard', (.7, .48, .05)))]; pr = [mat(f'Fruit {n}', c, .4) for n, c in (('apple', (.6, .05, .04)), ('lemon', (.85, .7, .05)), ('lime', (.3, .55, .05)), ('plum', (.2, .03, .15)), ('orange', (.9, .35, .02)))]
put('Square', box('Square', 30, 24, .2, (0, 0, -.1)), S, m=cob)
for i in range(8):
    x, y = -10 + 6 * (i % 4), 5 if i < 4 else -1; r = rad(180) if i >= 4 else 0
    st = put(f'Stall_{i+1}', box('Counter', 2.6, 1.0, .06, (0, 0, .85)), T, (x, y, 0), (0, 0, r), wd)
    for k in range(4): put(f'StallPole_{i+1}{k+1}', cyl('Pole', .03, 2.4 if k < 2 else 2.1, 8), T, (1.25 * (-1) ** k, .5 if k < 2 else -.6, 0), m=stl, parent=st)
    put(f'Awning_{i+1}', box('Awning', 2.9, 1.7, .04, base=False), T, (0, -.15, 2.3), (rad(13), 0, 0), aw[i % 4], st)
    for k in range(3):
        c = put(f'Crate_{i+1}{k+1}', box('Crate', .6, .7, .18), P, (-.8 + .8 * k, 0, .88), m=wd, parent=st)
        put(f'Fruit_{i+1}{k+1}', ball('Fruit', .28, 10, sc=(1, 1.15, .45)), P, (0, 0, .16), m=pr[(i + k) % 5], parent=c)
van = put('DeliveryVan', merge('VanBody', box('a', 1.9, 3.3, 1.9, (0, .75, 1.35)), box('b', 1.85, 1.5, 1.0, (0, -1.65, .9))), V_, (6.5, -7, 0), (0, 0, rad(62)), vn)
wsh = put('VanWindscreen', box('Windscreen', 1.7, .06, .75, base=False), V_, (0, -1.35, 1.75), (rad(-35), 0, 0), gls, van)
for k in (-1, 1):
    put(f'VanHeadlamp_{"LR"[k>0]}', cyl('Headlamp', .12, .04, 16, base=False, rot=(rad(90), 0, 0)), V_, (.65 * k, -2.4, .95), m=lit, parent=van); put(f'VanTailLamp_{"LR"[k>0]}', box('TailLamp', .14, .04, .3), V_, (.8 * k, 2.4, .8), m=tl, parent=van)
    d = put(f'VanRearDoor_{"LR"[k>0]}', box('RearDoor', .88, .05, 1.6, (-.44 * k, 0, 0)), V_, (.9 * k, 2.42, 1.3), m=vn, parent=van); put(f'VanDoorHandle_{"LR"[k>0]}', box('Handle', .04, .04, .2), V_, (-.8 * k, 0, 0), m=stl, parent=d)
    text(f'VanLettering_{"LR"[k>0]}', 'MARROW & PEAR', V_, (.96 * k, .75, 1.5), .32, (rad(90), 0, rad(90 * k)), wht, van)
    for y in (-1.5, 1.4): put(f'VanWheel_{"LR"[k>0]}{"FB"[y>0]}', cyl('Wheel', .36, .24, 20, base=False, rot=(0, rad(90), 0)), V_, (.86 * k, y, .36), m=blk, parent=van)
put('VanBumper', box('Bumper', 1.9, .1, .2), V_, (0, -2.42, .4), m=blk, parent=van)
for i in range(4): put(f'BayLine_{i+1}', box('BayLine', .1, 5.4, .01), S, (6.5 + (i - 1.5) * 3.2 * math.cos(rad(62)), -7 + (i - 1.5) * 3.2 * math.sin(rad(62)), .0), (0, 0, rad(62)), lit)
for i in range(5):
    p = put(f'LampColumn_{i+1}', cyl('LampColumn', .06, 4.2, 12), L, (-13 + 6 * i, 2, 0), m=blk)
    if i < 4:
        w_ = curve(f'Festoon_{i+1}', [(6 * t / 12, 0, 4.1 - 2.4 * (t / 12) * (1 - t / 12)) for t in range(13)], bevel=.012); put(f'Festoon_{i+1}', w_, L, m=blk, parent=p)
        for t in range(1, 6): put(f'Bulb_{i+1}{t}', ball('Bulb', .06, 8), L, (t, 0, 4.03 - 2.4 * (t / 6) * (1 - t / 6)), m=bulb, parent=p)
lamp('Sun', L, (8, -10, 16), 3, 'SUN', rot=(rad(45), rad(20), 0)); cam(L, (-2, -19, 8), (0, -1, 1), 30); finish()
