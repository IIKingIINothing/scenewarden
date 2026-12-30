import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=96)
H = coll('Hangar'); A = coll('Aircraft'); G = coll('Ground equipment'); F = coll('Floor markings'); L = coll('Lights')
flr = mat('Epoxy floor', (.5, .52, .53), .2); wl = mat('Cladding', (.6, .63, .66), .6); air = mat('Airframe white', (.86, .87, .88), .25); nvy = mat('Cheatline navy', (.02, .06, .22), .3); gls = mat('Cockpit glass', (.05, .08, .1), .05); blk = mat('Rubber', (.02, .02, .02), .9); alu = mat('Aluminium', (.7, .71, .73), .3, 1); red = mat('Bowser red', (.6, .03, .03), .3); yel = mat('Safety yellow', (.85, .62, .02), .5); lit = mat('Stud lens', (.9, .85, .5), emit=2)
put('HangarFloor', box('HangarFloor', 34, 28, .2, (0, 0, -.1)), H, m=flr); put('BackWall', box('BackWall', 34, .2, 9), H, (0, 14, 0), m=wl)
for k in (-1, 1): put(f'SideWall_{"WE"[k>0]}', box('SideWall', .2, 28, 9), H, (17 * k, 0, 0), m=wl)
for i in range(7):
    for k in (-1, 1): put(f'Stanchion_{i+1}{"WE"[k>0]}', box('Stanchion', .3, .3, 9), H, (16.7 * k, -13 + 4.3 * i, 0), m=alu)
    put(f'RoofBeam_{i+1}', box('RoofBeam', 33.5, .25, .5), H, (0, -13 + 4.3 * i, 8.6), m=alu)
ac = empty('Aircraft', A, (0, 0, 0), size=2)
prof = [(-6, .05), (-5.6, .45), (-4.6, .85), (-3, 1.05), (3, 1.05), (5.5, .7), (7.6, .2)]; n = 24
me = bpy.data.meshes.new('Fuselage'); me.from_pydata([(r * math.cos(2 * math.pi * i / n), y, r * math.sin(2 * math.pi * i / n)) for y, r in prof for i in range(n)], [], [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(6) for i in range(n)])
fu = put('Fuselage', me, A, (0, 0, 2.1), m=air, parent=ac)
def mir(o):
    m = o.modifiers.new('Mirror', 'MIRROR'); m.mirror_object = fu; m.use_axis[0] = True; m.use_mirror_merge = False; return o
mir(put('Wing', merge('Wing', box('a', 7.2, 1.9, .22, (4.5, 0, 0), base=False), box('b', .3, 1.2, .5, (8.0, .1, .1), base=False)), A, (0, -.4, 2.3), m=air, parent=ac))
mir(put('Tailplane', box('Tailplane', 2.6, .9, .12, (1.4, 0, 0), base=False), A, (0, 6.6, 2.4), m=air, parent=ac)); put('Fin', box('Fin', .14, 1.3, 2.2), A, (0, 6.6, 2.3), m=nvy, parent=ac)
mir(put('Cowling', merge('Cowling', cyl('a', .5, 1.8, 24, .62, base=False, rot=(rad(-90), 0, 0)), box('b', .25, .5, .2, (0, -.55, -.62), base=False)), A, (3.4, -1.7, 2.3), m=air, parent=ac))
mir(put('ExhaustStub', cyl('Exhaust', .08, .5, 12, base=False, rot=(rad(90), 0, 0)), A, (3.9, -.55, 2.0), m=alu, parent=ac))
hub = put('Propeller', merge('Propeller', *[box('b', .16, .05, 1.35, (0, 0, .7), rot=(0, rad(120 * i), 0), base=False) for i in range(3)]), A, (3.4, -2.75, 2.3), m=blk, parent=ac)
key(hub, 'rotation_euler', {1: 0., 97: rad(720)}, 1, 'LINEAR', 'EngineRun'); mir(hub)
sp = mir(put('Spinner', cyl('Spinner', .2, .35, 20, .03, base=False, rot=(rad(90), 0, 0)), A, (3.4, -2.85, 2.3), m=nvy, parent=ac))
for i in range(12): put(f'CabinWindow_{i+1:02}', cyl('CabinWindow', .17, .04, 16, base=False, rot=(0, rad(90), 0)), A, (1.03 * (-1) ** i, -2.4 + .9 * (i // 2), .25), m=gls, parent=fu)
put('Windscreen', box('Windscreen', 1.1, .06, .5, base=False), A, (0, -4.75, .62), (rad(-50), 0, 0), gls, fu)
for nme, x, y in (('Nose', 0, -4.6), ('MainL', -2.4, .5), ('MainR', 2.4, .5)): g_ = put(f'Gear{nme}', cyl('GearLeg', .07, 1.3, 10), A, (x, y, .4), m=alu, parent=ac); put(f'GearWheel{nme}', cyl('GearWheel', .36, .22, 20, base=False, rot=(0, rad(90), 0)), A, (0, 0, -.04), m=blk, parent=g_)
# ladder against the starboard side
ld = put('BoardingLadder', merge('BoardingLadder', *[box('s', .32, .9, .04, (.9 - .28 * i, 0, .3 + .3 * i)) for i in range(6)], box('t', .5, .9, .05, (-.95, 0, 2.05))), G, (2.45, 3.6, 0), m=yel)
for k in (-1, 1): put(f'LadderRail_{k+2}', box('LadderRail', .05, .05, 2.8, base=False), G, (0, .45 * k, 1.75), (0, rad(-43), 0), alu, ld); put(f'LadderCastor_{k+2}', cyl('Castor', .09, .06, 12, base=False, rot=(0, rad(90), 0)), G, (.95, .4 * k, .09), m=blk, parent=ld)
sd = put('FloorStud', cyl('FloorStud', .07, .02, 16), F, (2.45, 2.7, 0), m=lit); a = sd.modifiers.new('Array', 'ARRAY'); a.count = 10; a.use_relative_offset = False; a.use_object_offset = True; a.offset_object = ld
for i in range(14): put(f'BayStripe_{i+1:02}', box('BayStripe', .15, 1.4, .006), F, (-10 + 20 * (i % 2), -12 + 3.4 * (i // 2), 0), m=yel)
bw = empty('FuelTruck', G, (-12, -2.5, 0), (0, 0, rad(8)), size=1); put('TruckChassis', box('Chassis', 1.9, 6.4, .3, (0, 0, .75)), G, m=blk, parent=bw); put('TruckCab', box('TruckCab', 2.1, 1.6, 1.7), G, (0, -2.4, .9), m=red, parent=bw); put('TruckTank', cyl('TruckTank', .95, 4.2, 28, base=False, rot=(rad(90), 0, 0)), G, (0, .9, 1.85), m=alu, parent=bw); text('TruckText', 'JET A-1', G, (.97, .9, 1.8), .5, (rad(90), 0, rad(90)), red, bw)
for i in range(6): put(f'TruckWheel_{i+1}', cyl('TruckWheel', .45, .3, 20, base=False, rot=(0, rad(90), 0)), G, (.85 * (-1) ** i, (-2.2, 1.3, 2.4)[i // 2], .45), m=blk, parent=bw)
for i in range(8): put(f'SafetyCone_{i+1}', cyl('SafetyCone', .18, .55, 12, .03), G, (-7 + 2 * i, -8.5, 0), m=red)
for i in range(4): t = put(f'ToolCabinet_{i+1}', box('ToolCabinet', .9, .5, 1.0), G, (6 + 1.3 * i, 13, 0), m=red); [put(f'ToolDrawer_{i+1}{j+1}', box('ToolDrawer', .8, .03, .16), G, (0, -.26, .1 + .22 * j), m=alu, parent=t) for j in range(4)]
for i in range(6): p = put(f'HighBay_{i+1}', cyl('HighBay', .4, .3, 20, .15), L, (-10 + 10 * (i % 3), -5 + 10 * (i // 3), 8.1), m=alu); lamp(f'HighBayLight_{i+1}', L, (0, 0, -.1), 500, parent=p)
cam(L, (10, -13.5, 6), (0, 0, 2), 26); finish()
