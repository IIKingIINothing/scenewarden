import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=200, world=(0, 0, .002))
C = coll('Core'); R = coll('Habitat ring'); K = coll('Comms'); P = coll('Visiting craft'); S = coll('Solar'); X = coll('Bodies'); L = coll('Lights')
wht = mat('Hull white', (.8, .8, .8), .4); gry = mat('Hull grey', (.3, .31, .33), .5); gold = mat('Foil', (.8, .55, .15), .3, 1); cell = mat('Solar cell', (.02, .04, .18), .2); red = mat('Relay red', (.7, .03, .02), .4); blu = mat('Earth', (.05, .2, .5), .7); blk = mat('Nozzle', (.03, .03, .03), .4, 1); glw = mat('Window glow', (1, .85, .5), emit=3)
put('CoreModule', cyl('CoreModule', 1.3, 6, 32, base=False), C, m=wht)
for i in range(6): put(f'CoreBand_{i+1}', ring('CoreBand', 1.32, .05, 32), C, (0, 0, -2.5 + i), m=gry)
hub = empty('RingHub', R, size=2); key(hub, 'rotation_euler', {1: 0., 201: rad(120)}, 2, 'LINEAR', 'RingSpin')
put('RingTruss', ring('RingTruss', 7, .18, 64), R, m=gry, parent=hub)
for i in range(8):
    a = 2 * math.pi * i / 8 + .3; m_ = put(f'RingModule_{i+1}', cyl('RingModule', .7, 2.6, 24, base=False, rot=(rad(90), 0, 0)), R, (7 * math.cos(a), 7 * math.sin(a), 0), (0, 0, a), wht, hub)
    for j in range(3): put(f'RingWindow_{i+1}{j+1}', cyl('RingWindow', .13, .06, 12, base=False, rot=(0, rad(90), 0)), R, (.7, -.8 + .8 * j, 0), m=glw, parent=m_)
    if i % 2 == 0: put(f'Spoke_{i//2+1}', cyl('Spoke', .15, 5.6, 12, off=(3.6, 0, 0), rot=(0, rad(90), 0)), R, (0, 0, 0), (0, 0, a), gry, hub)
earth = put('Earth', ball('Earth', 3, 32), X, (17, 9, -8), m=blu)
relay = put('RelaySat', box('RelayBus', .8, .8, 1.1, base=False), X, (-14, 6, 7), m=red); key(relay, 'location', {1: -14., 200: -4.}, 0, name='RelayDrift'); key(relay, 'location', {1: 6., 200: 13.}, 1)
for k in (-1, 1): put(f'RelayPanel_{k+2}', box('RelayPanel', 1.8, .7, .04, base=False), X, (1.4 * k, 0, 0), m=cell, parent=relay)
sci = put('ScienceSat', box('ScienceBus', .7, .7, .9, base=False), X, (12, -9, 8), m=wht)
for k in (-1, 1): put(f'SciencePanel_{k+2}', box('SciencePanel', 1.5, .6, .04, base=False), X, (1.2 * k, 0, 0), m=cell, parent=sci)
mt = put('DishMast', cyl('DishMast', .14, 1.8, 14), K, (7 * math.cos(1.1), 7 * math.sin(1.1), .3), m=gry, parent=hub)
nul = empty('Null.004', K, (0, 0, 1.8), parent=mt); c = nul.constraints.new('DAMPED_TRACK'); c.target = earth; c.track_axis = 'TRACK_Z'
def world_copy(o): c = o.constraints.new('COPY_ROTATION'); c.target = nul; c.owner_space = c.target_space = 'WORLD'; return o
n = 28; me = bpy.data.meshes.new('Dish'); rr = [.05, .4, .8, 1.15, 1.4]; me.from_pydata([(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), .1 + .28 * r * r) for r in rr for i in range(n)], [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)] + [tuple(range(n))])
dish = world_copy(put('MainDish', me, K, (0, 0, 1.8), m=wht, parent=mt)); put('FeedHorn', cyl('FeedHorn', .1, .3, 14, .05, base=False), K, (0, 0, 1.1), m=gold, parent=dish)
for i in range(3): put(f'FeedStrut_{i+1}', cyl('FeedStrut', .02, 1.15, 6, off=(0, 0, .575)), K, (1.0 * math.cos(2.094 * i), 1.0 * math.sin(2.094 * i), .38), (0, rad(-57), 2.094 * i), gry, dish)
for i in range(3): a = 2.6 + 1.6 * i; b = put(f'AntennaBase_{i+1}', cyl('AntennaBase', .12, .9, 12), K, (7 * math.cos(a), 7 * math.sin(a), .5), m=gry, parent=hub); w_ = world_copy(put(f'HelixAntenna_{i+1}', merge('Helix', cyl('a', .06, 1.4, 10), cyl('b', .28, .04, 16)), K, (0, 0, .9), m=gold, parent=b))
# visiting craft share the approach
act = None
for tag, port, body in (('Crew', (0, 0, 3.05), wht), ('Cargo', (0, 0, -3.05), gry)):
    pt = empty(f'Port_{tag}', C, port, (0 if tag == 'Crew' else math.pi, 0, 0)); put(f'PortCollar_{tag}', ring('PortCollar', .7, .1, 28), C, m=gold, parent=pt)
    cp = put(f'{tag}Capsule', cyl('Capsule', .65, 1.8, 28, 1.05, off=(0, 0, 1.1)), P, (0, 0, 12), m=body, parent=pt)
    put(f'{tag}Trunk', cyl('Trunk', 1.05, 1.2, 28), P, (0, 0, 2.0), m=gry, parent=cp); put(f'{tag}Nozzle', cyl('Nozzle', .25, .4, 16, .4), P, (0, 0, 3.2), m=blk, parent=cp)
    for i in range(2): put(f'{tag}Array_{i+1}', box('Array', 2.4, .8, .04, base=False), P, (2.3 * (-1) ** i, 0, 2.6), (rad(90), 0, 0), cell, cp)
    for i in range(4): put(f'{tag}Thruster_{i+1}', cyl('Thruster', .07, .2, 10), P, (1.05 * math.cos(1.57 * i + .78), 1.05 * math.sin(1.57 * i + .78), 1.9), m=blk, parent=cp)
    if act is None: key(cp, 'location', {20: 12., 120: 0.}, 2, name='Approach'); act = cp.animation_data
    else: cp.animation_data_create(); cp.animation_data.action = act.action; cp.animation_data.action_slot = act.action_slot
    ht = put(f'Hatch_{tag}', cyl('Hatch', .5, .06, 24, off=(.5, 0, 0)), C, (-.5, 0, -.3), m=gry, parent=pt)
for k in (-1, 1):
    bm_ = put(f'SolarBoom_{"PS"[k>0]}', cyl('SolarBoom', .1, 11, 12, base=False, rot=(0, rad(90), 0), off=(6.8 * k, 0, 0)), S, (0, 0, 2.0), m=gry)
    c = bm_.constraints.new('LOCKED_TRACK'); c.track_axis = 'TRACK_Y'; c.lock_axis = 'LOCK_X'; c.target = earth
    for i in range(6): put(f'SolarWing_{"PS"[k>0]}{i+1}', box('SolarWing', 1.3, 2.2, .04, base=False), S, ((8.8 + 1.45 * (i % 3)) * k - 0 * i, 1.2 * (-1) ** (i // 3), 0), m=cell, parent=bm_)
sun = lamp('Sun', L, (20, -20, 20), 4, 'SUN', rot=(rad(50), rad(30), 0)); cam(L, (18, -26, 12), (0, 0, 1), 28); finish()
