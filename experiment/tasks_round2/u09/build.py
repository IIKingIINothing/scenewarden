import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start()
R = coll('Newsroom shell'); D = coll('Desk layout'); F = coll('Loose furniture'); L = coll('Lights'); LIB = coll('Library'); LD = coll('LIB_Desk', LIB); LM = coll('LIB_Monitor', LIB)
car = mat('Carpet tile', (.12, .14, .17), 1); wl = mat('Wall', (.82, .82, .8), .9); lam = mat('White laminate', (.8, .8, .78), .3); blk = mat('Black plastic', (.02, .02, .025), .4); gry = mat('Grey plastic', (.4, .4, .42), .5); alu = mat('Aluminium', (.65, .66, .68), .3, 1); scr = mat('Screen', (.05, .15, .3), .1, emit=1); fab = mat('Chair fabric', (.5, .12, .05), .9); grn = mat('Exit green', (.0, .4, .12), emit=2); wht = mat('Paper', (.9, .9, .9)); lf = mat('Plant', (.05, .2, .04), 1)
put('Floor', box('Floor', 16, 11, .1, (0, 0, -.05)), R, m=car); put('Wall_N', box('Wall', 16, .2, 3), R, (0, 5.6, 0), m=wl); put('Wall_W', box('Wall', .2, 11, 3), R, (-8.1, 0, 0), m=wl); put('Wall_E', box('Wall', .2, 11, 3), R, (8.1, 0, 0), m=wl)
door = put('FireDoor', box('FireDoor', .08, 1.0, 2.1), R, (7.97, 3.4, 0), m=gry); put('FireDoorBar', box('Bar', .06, .8, .06), R, (-.06, 0, 1), m=alu, parent=door)
put('FireDoorSign', box('Sign', .04, .6, .22), R, (-.02, 0, 2.25), m=grn, parent=door); text('FireDoorText', 'FIRE DOOR', R, (-.05, 0, 2.3), .1, (rad(90), 0, rad(-90)), wht, door)
main = put('MainDoor', box('MainDoor', .08, 1.6, 2.1), R, (-7.97, -3, 0), m=lam); text('MainDoorText', 'ENTRANCE', R, (.06, 0, 2.3), .12, (rad(90), 0, rad(90)), blk, main)
# library assets, modelled in centimetres
put('Panel', merge('Panel', box('a', 60, 3, 35, (0, 0, 32)), box('b', 6, 4, 6, (0, 2, 32))), LM, m=blk); put('Screen', box('Screen', 57, .4, 32, (0, -1.8, 32)), LM, m=scr); put('Neck', box('Neck', 5, 2.5, 30, (0, 4, 16)), LM, m=alu); put('Foot', box('Foot', 26, 18, 1.5, (0, 3, .75)), LM, m=alu)
dk = put('DeskTop', box('DeskTop', 160, 80, 3, (0, 0, 72.5)), LD, m=lam)
for i in range(4): put(f'DeskLeg_{i+1}', box('DeskLeg', 5, 5, 71), LD, (75 * (-1) ** i, 35 * (-1) ** (i // 2), 0), m=alu)
put('Pedestal', box('Pedestal', 40, 55, 58), LD, (50, 5, 0), m=gry)
pr = put('Printer', box('Printer', 38, 34, 20), LD, (54, 15, 74), m=gry); put('PrinterTray', box('Tray', 26, 16, 2), LD, (0, -24, 4), m=blk, parent=pr)
put('Keyboard', box('Keyboard', 44, 14, 2), LD, (-10, -22, 74), m=blk); put('Mouse', ball('Mouse', 4, 10, sc=(.7, 1, .5)), LD, (20, -22, 75), m=blk)
ch = put('ChairSeat', box('ChairSeat', 48, 48, 8), LD, (-8, -70, 45), (0, 0, .2), fab); put('ChairBack', box('ChairBack', 44, 6, 55), LD, (0, -24, 12), m=fab, parent=ch); put('ChairStem', cyl('ChairStem', 3, 40, 10), LD, (0, 0, -40), m=alu, parent=ch); put('ChairBase', cyl('ChairBase', 30, 5, 5), LD, (0, 0, -45), m=blk, parent=ch)
m_ = empty('Display', LD, (-10, 12, 74), size=20); m_.instance_type = 'COLLECTION'; m_.instance_collection = LM
vl = bpy.context.view_layer; vl.layer_collection.children['Library'].exclude = True
final = {1: 0, 2: 3, 3: 1, 4: 4, 5: 2, 6: 3, 7: 0, 8: 2, 9: 4, 10: 1}   # slot along the island
for n in range(1, 11):
    isl = 0 if n <= 5 else 1
    if n in (1, 6): I = empty(f'Island_{isl+1}', D, (0, 2.6 - 4.6 * isl, 0), size=1)
    p = empty(f'Pod.{n:03}', D, (-5.6 + 2.7 * ((n - 1) % 5), 0, 0), (0, 0, rad(180) if isl else 0), I, .5); p.scale = (.01,) * 3
    p.delta_location = (2.7 * (final[n] - (n - 1) % 5), 0, 0); p.instance_type = 'COLLECTION'; p.instance_collection = LD
for i in range(3):
    w_ = empty(f'WallDisplay_{i+1}', D, (-4 + 4 * i, 5.4, 1.2), size=.4); w_.scale = (.022,) * 3; w_.instance_type = 'COLLECTION'; w_.instance_collection = LM
mt = put('MeetingTable', cyl('MeetingTable', 1.0, .05, 32, off=(0, 0, .73)), F, (-4.6, -4.4 + .3, 0), m=lam, sc=(1, .8, 1)); put('MeetingTableStem', cyl('Stem', .08, .7), F, m=alu, parent=mt)
for i in range(14):
    b = put(f'ArchiveBox_{i+1:02}', box('ArchiveBox', .4, .35, .3), F, (1 + .55 * (i % 7), -5.1, .3 * (i // 7)), (0, 0, random.uniform(-.05, .05)), wht); put(f'ArchiveLabel_{i+1:02}', box('Label', .15, .01, .1), F, (0, .18, .12), m=blk, parent=b)
for i in range(5):
    p = put(f'PlantPot_{i+1}', cyl('Pot', .2, .4, 16, .26), F, (-7.4 + 3.7 * i, 4.9, 0), m=blk); put(f'Plant_{i+1}', ball('Plant', .4, 10, sc=(1, 1, 1.4)), F, (0, 0, .9), m=lf, parent=p)
for i in range(10): t = put(f'CeilingTray_{i+1:02}', box('CeilingTray', 1.2, .3, .08), L, (-6 + 3 * (i % 5), -2.3 + 4.6 * (i // 5), 2.9), m=wht); lamp(f'Tube_{i+1:02}', L, (0, 0, -.1), 60, parent=t)
cam(L, (-6, -9.5, 5.5), (1, 1, .5), 26); finish()
