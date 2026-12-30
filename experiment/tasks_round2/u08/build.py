import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=220)
C = coll('Lock chamber'); G = coll('Gates'); M = coll('Machinery'); W = coll('Water'); B = coll('Narrowboat'); K = coll('Towpath'); L = coll('Lights')
stn = mat('Lock stone', (.38, .35, .3), .9); tim = mat('Black timber', (.03, .03, .03), .7); wht = mat('White beam end', (.85, .85, .82)); irn = mat('Cast iron', (.08, .08, .09), .5, 1); wat = mat('Canal water', (.05, .12, .1), .05); grs = mat('Grass', (.09, .2, .05), 1); bwd = mat('Boat red', (.45, .03, .03), .3); bgr = mat('Boat green', (.02, .16, .08), .3); brk = mat('Cottage brick', (.42, .18, .11), .9); gvl = mat('Gravel', (.45, .4, .32), 1)
for k in (-1, 1):
    put(f'ChamberWall_{"WE"[k>0]}', box('ChamberWall', .6, 30, 3.5, (0, 0, -1.75)), C, (3.3 * k, 0, 0), m=stn)
    for i in range(14): put(f'CopingStone_{"WE"[k>0]}{i+1:02}', box('Coping', .75, 2.05, .15), C, (3.35 * k, -14 + 2.15 * i, 0), m=stn)
    put(f'Bank_{"WE"[k>0]}', box('Bank', 14, 30, .3, (0, 0, -.16)), K, (10.6 * k, 0, 0), m=grs)
    put(f'Towpath_{"WE"[k>0]}', box('Path', 1.6, 30, .04), K, (9.8 * k, 0, 0), m=gvl)
put('ChamberFloor', box('ChamberFloor', 6, 30, .3, (0, 0, -3.4)), C, m=stn)
# winch on the east side
wn = put('HandWinch', merge('HandWinch', box('a', 2.0, .7, .25), box('b', .12, .6, .75, (.75, 0, .6)), box('c', .12, .6, .75, (-.85, 0, .6))), M, (6.0, -1, 0), m=irn)
rk = put('Carriage', box('Carriage', .3, .3, .12, base=False), M, (-.4, 0, .9), m=irn, parent=wn); key(rk, 'location', {30: -.4, 90: -1.0}, 0, name='CarriageTravel')
put('WinchRail', box('WinchRail', 1.8, .12, .06), M, (-.1, 0, .78), m=irn, parent=wn)
dr = put('WinchDrum', cyl('Drum', .16, .5, 16, base=False, rot=(rad(90), 0, 0)), M, (.4, 0, .6), m=tim, parent=wn); drive(dr, 'rotation_euler', '(x + 0.4) * 10', 1, x=(rk, 'location[0]'))
hd = put('WinchCrank', box('Crank', .06, .05, .5, (0, .3, .25)), M, m=irn, parent=dr); put('WinchGrip', cyl('Grip', .03, .2, 10, base=False, rot=(rad(90), 0, 0)), M, (0, .4, .5), m=wht, parent=hd)
# gate leaves
leaf = {}
for tag, k in (('E', 1), ('W', -1)):
    h = empty(f'Heel_{tag}', G, (3.0 * k, 3, 0), size=.6); leaf[tag] = h
    put(f'Leaf_{tag}', box('Leaf', 3.0, .22, 2.9, (-1.5 * k, 0, -1.45)), G, m=tim, parent=h)
    for i in range(3): put(f'LeafRail_{tag}{i+1}', box('LeafRail', 2.9, .1, .2, (-1.5 * k, -.15, 0)), G, (0, 0, -.5 - i), m=tim, parent=h)
    bm_ = put(f'BalanceBeam_{tag}', box('BalanceBeam', 5, .3, .3, (1.0 * k, 0, .55)), G, m=tim, parent=h); put(f'BeamTip_{tag}', box('BeamTip', .5, .32, .32, (3.75 * k, 0, .55)), G, m=wht, parent=bm_)
c = leaf['E'].constraints.new('TRANSFORM'); c.target = rk; c.target_space = 'WORLD'; c.owner_space = 'LOCAL'; c.map_from = 'LOCATION'; c.map_to = 'ROTATION'
c.from_min_x, c.from_max_x = 5.0, 5.6; c.map_to_z_from = 'X'; c.to_min_z_rot, c.to_max_z_rot = rad(-78), 0
c = leaf['W'].constraints.new('COPY_ROTATION'); c.target = leaf['E']; c.owner_space = c.target_space = 'LOCAL'; c.use_x = c.use_y = False; c.invert_z = True
bol = {}
for i in range(8): bol[i] = put(f'Bollard_{i+1:02}', cyl('Bollard', .14, .9, 16, .11, off=(0, 0, -.45)), K, (4.0 if i < 4 else -4.0, -10 + 3 * (i % 4), .9), m=irn)
pd = put('Paddle', box('Paddle', .8, .08, .9), M, (2.2, 3.4, -3), m=irn); drive(pd, 'location', '-3 + min(max((1.6 - d) / 0.6, 0), 1) * 0.8', 2, d=('DIFF', rk, bol[3]))
put('PaddleRod', cyl('PaddleRod', .04, 3.2, 8), M, (0, 0, .9), m=irn, parent=pd)
wl = put('Water_chamber', box('WaterC', 5.9, 17.8, .05), W, (0, -6, -1.9), m=wat); drive(wl, 'location', '-1.9 + (z + 3) * 1.25', 2, z=(pd, 'location[2]'))
put('Water_upper', box('WaterU', 5.9, 11.9, .05), W, (0, 9, -.9), m=wat)
bt = empty('Boat', B, (0, -9, 0), parent=None, size=1); key(bt, 'location', {110: -9, 210: 6.5}, 1, name='Passage'); drive(bt, 'location', 'w', 2, w=(wl, 'location[2]'))
put('Hull', box('Hull', 2.1, 9, .9, (0, 0, .15)), B, m=bgr, parent=bt); put('Cabin', box('Cabin', 1.7, 6, .9), B, (0, -.6, .6), m=bwd, parent=bt); put('Tiller', box('Tiller', .06, .9, .06), B, (0, -4.6, 1.2), m=wht, parent=bt); put('Chimney', cyl('Chimney', .09, .5), B, (.4, 1.5, 1.5), m=irn, parent=bt)
for i in range(8): put(f'Porthole_{i+1}', cyl('Porthole', .15, .04, 16, base=False, rot=(0, rad(90), 0)), B, (.86 * (-1) ** i, -2.6 + 1.3 * (i // 2), 1.1), m=wht, parent=bt)
ct = put('LockCottage', box('LockCottage', 5, 7, 3), K, (13.5, 6, 0), m=brk); put('CottageRoof', cyl('Roof', 5, 1.8, 4, .5, off=(0, 0, .9), rot=(0, 0, rad(45))), K, (0, 0, 3), m=tim, parent=ct, sc=(.8, 1.1, 1))
for i in range(4): put(f'CottageWindow_{i+1}', box('CottageWindow', .06, .9, 1.1), K, (-2.5, -2.5 + 1.6 * i, 1), m=wht, parent=ct)
for i in range(16): p = put(f'RailPost_{i+1:02}', cyl('RailPost', .05, 1.1, 8), K, (-11.0, -14 + 1.85 * i, 0), m=wht); put(f'RailBar_{i+1:02}', box('RailBar', .05, 1.85, .08, (0, .92, 1)), K, m=wht, parent=p)
for i in range(10): put(f'Shrub_{i+1:02}', ball('Shrub', random.uniform(.4, .8), 10), K, (random.uniform(10.5, 16.5), random.uniform(-13, 0), .3), m=grs)
lamp('Sun', L, (10, -10, 20), 3, 'SUN', rot=(rad(40), rad(25), 0)); cam(L, (15, -17, 9), (1, 0, -.5), 30); finish()
