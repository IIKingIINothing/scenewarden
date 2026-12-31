import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=140); room = coll('Building'); A = coll('Line A'); B = coll('Line B'); st = coll('stock'); hp = coll('helpers')
hall(room, 18, 12, 5)
steel, rub, blue, card, red = mat('galv', (.55, .57, .6), .35, .9), mat('belt rubber', (.04, .04, .045), .8), mat('guard blue', (.05, .16, .4)), mat('kraft', (.5, .34, .18), .9), mat('estop', (.7, .04, .03))
for i, x in enumerate((-6, 0, 6)): put(f'col_{i+1}', box('col', .35, .35, 5), room, (x, 5.6, 0), m=steel)
def line(c, y, t, path, first, times, n0):
    put(f'belt_{t}', box('belt', 9, .7, .06), c, (0, y, .80), m=rub)
    put(f'siderail_{t}1', box('rail', 9.1, .05, .16), c, (0, y - .39, .78), m=blue); put(f'siderail_{t}2', box('rail', 9.1, .05, .16), c, (0, y + .39, .78), m=blue)
    leg = merge('leg', box('a', .08, .08, .78, (0, -.36, .39)), box('b', .08, .08, .78, (0, .36, .39)), box('c', .05, .7, .05, (0, 0, .3)))
    many(f'leg_{t}', leg, c, [(x, y, 0) for x in (-4.2, -2.1, 0, 2.1, 4.2)], steel)
    many(f'end_drum_{t}', cyl('enddrum', .08, .72, rot=(rad(90), 0, 0), base=False), c, [(x, y, .79) for x in (-4.5, 4.5)], steel)
    put(f'gearmotor_{t}', merge('gm', box('a', .3, .25, .25), cyl('b', .1, .35, off=(.3, 0, .13), rot=(0, rad(90), 0))), c, (3.4, y - .2, .45), m=blue)
    p = put(path, curve(path, [(-4.3, y, .86), (-1.5, y, .86), (1.5, y, .86), (4.3, y, .86)]), hp); p.hide_render = True
    bx = box('carton_' + t, .45, .4, .32)
    for i, f in enumerate(times):
        o = put('carton' + (f'.{i+n0:03}' if i + n0 else ''), bx, st, m=card)
        k = o.constraints.new('FOLLOW_PATH'); k.target = p; k.use_fixed_location = True
        for fr, v in ((f, 0.), (f + 80, 1.)):
            k.offset_factor = v; k.keyframe_insert('offset_factor', frame=fr)
        if f > 1:
            for fr, v in ((1, 0.), (f, 1.)):
                o.scale = (v,) * 3; o.keyframe_insert('scale', frame=fr)
        for fc in curves_of(o):
            for q in fc.keyframe_points: q.interpolation = 'CONSTANT' if fc.data_path == 'scale' else 'LINEAR'
line(A, -3, 'A', 'NurbsPath.003', 0, (-60, -40, -20, 1, 20, 40), 0)
line(B, 0, 'B', 'NurbsPath.004', 0, (30, 45, 60), 6)
pl = pallet('EUR pallet'); many('pallet', pl, st, [(-7, 4, 0), (-5.4, 4, 0), (7, 4.2, 0), (7, -4.6, 0)], card)
many('Cube', box('case', .55, .45, .4), st, [(-7.2, 4, .14), (-6.7, 4.1, .14), (-5.4, 4, .14), (7, 4.2, .14)], card, first=20)
many('barrel', drum('barrel'), st, [(-8, -4, 0), (-8, -4.7, 0), (-7.3, -4.7, 0)], blue)
put('estop_post', merge('estop', cyl('a', .03, 1.1), box('b', .12, .1, .16, (0, 0, 1.15))), room, (6, -1.5, 0), m=red)
text('sign line', 'PACKING HALL 2', room, (0, 5.95, 3.6), .5, m=blue)
for i, x in enumerate((-5, 0, 5)): lamp(f'Area.{i:03}', room, (x, -1, 4.7), 300, 'AREA')
cam(room, (10, -13, 7), (0, 0, .5)); finish()
