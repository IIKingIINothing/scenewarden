import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=150)
B = coll('Building'); D = coll('Dome'); T = coll('Telescope'); I = coll('Interior'); G = coll('Grounds'); L = coll('Lighting')
conc = mat('Concrete', (.5, .49, .47), .8); alu = mat('Aluminium', (.75, .76, .78), .3, 1); wht = mat('Dome white', (.85, .85, .85), .4); dark = mat('Dark enamel', (.04, .05, .07), .3)
wood = mat('Floor boards', (.35, .2, .1), .6); grass = mat('Grass', (.07, .16, .04), 1); red = mat('Beacon red', (.8, .02, .02), emit=3)
put('Ground', box('Ground', 36, 36, .4, (0, 0, -.2)), G, m=grass)
R = 5
for i in range(24):
    a = 2 * math.pi * i / 24
    if i in (17, 18): continue
    put(f'WallPanel_{i+1:02}', box('WallPanel', 1.32, .25, 3.5), B, (R * math.cos(a), R * math.sin(a), 0), (0, 0, a + rad(90)), conc)
put('Slab', cyl('Slab', 5.1, .15, 48), B, m=conc)
put('WallRing', ring('WallRing', 5, .15, 48), B, (0, 0, 3.5), m=alu)
console = empty('Console', I, (3.6, -1.5, .15), size=.4); console['sequence'] = 0.0
put('ConsoleDesk', box('ConsoleDesk', 1.2, .6, .9), I, parent=console, m=dark); put('ConsoleScreen', box('ConsoleScreen', .7, .05, .45, (0, 0, .25)), I, (0, .15, .92), m=alu, parent=console)
key(console, '["sequence"]', {20: 0., 120: 1.}, interp='LINEAR', name='NightSequence')
dome = empty('Dome', D, (0, 0, 3.6), size=2)
drive(dome, 'rotation_euler', 's * 1.4', 2, s=(console, '["sequence"]'))
# shell: hemisphere of gores with an open slot facing -Y
for i in range(22):
    a = rad(-90 + 26) + (2 * math.pi - rad(52)) * i / 22; b = a + (2 * math.pi - rad(52)) / 22; v = []; f = []
    for j in range(9):
        e = rad(5 + 85 * j / 8)
        for t in (a, b): v.append((5.1 * math.cos(e) * math.cos(t), 5.1 * math.cos(e) * math.sin(t), 5.1 * math.sin(e)))
    for j in range(8): f.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2))
    me = bpy.data.meshes.new('Gore'); me.from_pydata(v, [], f); put(f'Gore_{i+1:02}', me, D, m=wht, parent=dome)
put('DomeSkirt', ring('DomeSkirt', 5.1, .12, 48), D, (0, 0, .1), m=alu, parent=dome)
for k in (0, 1): put(f'ShutterTrack_{k+1}', box('ShutterTrack', 5.2, .12, .12), D, (.9, -5.25, .35 + 3.7 * k), m=alu, parent=dome)
sh = put('Shutter', box('Shutter', 2.5, .1, 3.6), D, (0, -5.35, .5), m=wht, parent=dome)
drive(sh, 'location', 'min(max((a - 0.35) / 0.7, 0), 1) * 1.6', 0, a=(dome, 'rotation_euler[2]'))
c = sh.constraints.new('LIMIT_LOCATION'); c.owner_space = 'LOCAL'; c.use_min_x = c.use_max_x = True; c.min_x = 0; c.max_x = 1.6
for k in range(5): put(f'ShutterRib_{k+1}', box('ShutterRib', .06, .08, 3.5), D, (-1.1 + .55 * k, -.09, .05), m=alu, parent=sh)
put('ShutterMotor', box('ShutterMotor', .35, .25, .25), D, (0, -.2, .1), m=dark, parent=sh)
# telescope
put('Pier', cyl('Pier', .45, 2.4, 24, .3), T, (0, 0, .15), m=conc)
fork = empty('Fork', T, (0, 0, 2.55))
drive(fork, 'rotation_euler', 'r', 2, r=(dome, 'rotation_euler[2]'))
for k in (-1, 1): put(f'ForkArm_{"LR"[k>0]}', box('ForkArm', .12, .3, 1.3), T, (.5 * k, 0, 0), m=dark, parent=fork)
tube = empty('TubeAxis', T, (0, 0, 1.1), (rad(-38), 0, 0), parent=fork)
put('Tube', cyl('Tube', .42, 2.8, 32, base=False, rot=(rad(90), 0, 0)), T, (0, -.4, 0), m=wht, parent=tube)
put('Finder', cyl('Finder', .07, .7, 12, base=False, rot=(rad(90), 0, 0)), T, (.2, 0, .5), m=dark, parent=tube)
put('Eyepiece', cyl('Eyepiece', .05, .25, 12), T, (0, .7, .42), m=dark, parent=tube)
# rising observing platform
pl = put('Gantry', box('Gantry', 1.6, 1.4, .08), I, (0, 2.4, .5), m=wood)
drive(pl, 'location', '0.5 + x * 0.75', 2, x=(sh, 'LOC_X', 'LOCAL_SPACE'))
for i in range(6): put(f'GantryPost_{i+1}', cyl('GantryPost', .025, .95, 8), I, (-.75 + .75 * (i % 3), .65 if i < 3 else -.65, .08) if i != 4 else (.75, 0, .08), m=alu, parent=pl)
put('Stool', cyl('Stool', .18, .5, 16), I, (.35, .1, .08), m=dark, parent=pl)
put('GantryLadder', box('GantryLadder', .45, .05, 1.1, (0, 0, -.55)), I, (0, .75, 0), m=alu, parent=pl)
put('Gallery', box('Gallery', 2.6, 1.45, .08), B, (0, 3.86, 1.7), m=wood)
for i in range(4): put(f'GalleryLeg_{i+1}', box('GalleryLeg', .08, .08, 1.55), B, (1.2 * (-1) ** i, 3.25 if i < 2 else 4.45, .15), m=alu)
for k in (-1, 1): put(f'GalleryRail_{"LR"[k>0]}', box('GalleryRail', .04, 1.4, .95), B, (1.25 * k, 3.86, 1.78), m=alu)
for i in range(4):
    a = rad(45 + 90 * i)
    lo = lamp(f'WallLamp_{i+1}', L, (4.4 * math.cos(a), 4.4 * math.sin(a), 2.8), 60, rgb=(1, .3, .2))
    drive(lo.data, 'energy', '60 - 30 * x', x=(sh, 'LOC_X', 'LOCAL_SPACE'))
    put(f'WallLampCase_{i+1}', ball('LampCase', .1), L, (4.6 * math.cos(a), 4.6 * math.sin(a), 2.8), m=red)
for i in range(18): put(f'Paver_{i+1:02}', box('Paver', .9, .6, .05), G, (random.uniform(-.1, .1), -6 - .65 * i, 0), (0, 0, random.uniform(-.08, .08)), conc)
for i in range(16):
    a = 2 * math.pi * i / 16 + .2; r = random.uniform(9, 16)
    t = put(f'Pine_{i+1:02}', cyl('PineTrunk', .12, 1.2, 8), G, (r * math.cos(a), r * math.sin(a), 0), m=wood)
    put(f'PineCrown_{i+1:02}', cyl('PineCrown', 1, 2.8, 10, .02), G, (0, 0, .8), m=grass, parent=t)
sun = lamp('Moonlight', L, (10, -10, 15), 1.5, 'SUN', (.6, .7, 1), (rad(40), rad(20), 0))
cam(L, (9, -14, 6), (0, 0, 3)); finish()
