import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); C = coll('Court'); S = coll('Stand'); H = coll('Collection 7'); X = coll('match day')
flr = mat('maple_floor', (.65, .45, .25), .2); key_ = mat('paint_key', (.1, .25, .5)); ln = mat('line_white', (.95, .95, .95)); con = mat('concrete', (.5, .5, .5)); sr = mat('seat_red', (.7, .05, .05)); sb = mat('seat_blue', (.05, .15, .55)); st = mat('steel', (.55, .56, .6), .3, 1); blk = mat('black', (.03, .03, .03)); org = mat('basketball', (.8, .3, .06)); gl = mat('backboard', (.85, .92, .95), .05); ye = mat('yellow', (.95, .75, .05)); wh = mat('white', (.92, .92, .92))
put('court_floor', box('cf', 17, 30, .1), C, (0, 0, -.1), m=flr)
for sg, n in ((-1, 'S'), (1, 'N')):
    put('key_' + n, box('ky', 4.9, 5.8, .004), C, (0, sg * 11.1, 0), m=key_); put('backboard_' + n, box('bb', 1.8, .05, 1.05), C, (0, sg * 12.8, 2.9), m=gl); put('hoop_' + n, ring('hp', .23, .01, 24, 6), C, (0, sg * 12.4, 3.05), m=org)
    put('hoop_post_' + n, box('hpst', .2, .2, 3.2), C, (0, sg * 14.3, 0), m=blk); put('hoop_arm_' + n, box('ha', .12, 1.5, .12), C, (0, sg * 13.55, 3.1), m=blk)
for n, x, y, w, l in (('side_E', 7.5, 0, .05, 28), ('side_W', -7.5, 0, .05, 28), ('base_N', 0, 14, 15, .05), ('base_S', 0, -14, 15, .05), ('halfway', 0, 0, 15, .05)): put('line_' + n, box('ln', w, l, .005), C, (x, y, 0), m=ln)
# stand along the east side; the rows run along y, spectators look at the court (-x)
for r in range(1, 5): put(f'stand_step_{r}', box('stp', .95, 21, .4 * r), S, (10.2 + .95 * r, 0, 0), m=con)
seat = lambda: merge('seat', box('a', .42, .44, .05, off=(0, 0, .42)), box('b', .05, .44, .42, off=(.21, 0, .66)), box('c', .06, .06, .4, off=(.1, 0, .2)))
hn = iter(['Empty.003', 'Empty', 'Empty.012', 'Empty.004', 'Empty.009', 'Empty.001', 'Empty.010', 'Empty.002', 'Empty.005', 'Empty.007'])
for r in range(5):
    x, z = 10.2 + .95 * r, .4 * r; o = put(f'seats_row{r + 1}', seat(), S, (x, -9.6, z), m=(sr, sb)[r % 2])
    a = empty(next(hn), H, (x, -9.6 + .56, z), size=.1); b = empty(next(hn), H, (x, -9.6 + 10.1, z), size=.1)
    for nm, e, n in (('Array', a, 16), ('Array.001', b, 2)): m = o.modifiers.new(nm, 'ARRAY'); m.count = n; m.use_relative_offset = False; m.use_object_offset = True; m.offset_object = e
for i in range(6): put(f'rail_post.{i:03}', cyl('rp', .025, 1.1, 8), S, (15, -10 + i * 4, 1.6), m=st)
put('rail_top', box('rt', .05, 20.2, .05), S, (15, 0, 2.7), m=st)
put('scorer_table', box('sct', .7, 4, .75), X, (-8.8, 0, 0), m=blk); put('score_screen', box('ss', .1, 3, 1.4), X, (-10, 0, 3), m=blk); text('score_text', '64 : 61', X, (-9.93, 0, 3.5), .6, (rad(90), 0, rad(90)), ye)
for i in range(3): put(f'scorer_chair.{i:03}', box('sch', .45, .45, .5), X, (-9.6, -1.2 + i * 1.2, 0), m=sb)
for sg, n in ((-1, 'home'), (1, 'away')):
    put('bench_' + n, box('bn', .4, 5, .45), X, (-8.8, sg * 6, 0), m=(sr, sb)[sg > 0])
    for i in range(3): put(f'bottle_{n}_{i}', cyl('bt', .035, .22, 10), X, (-8.3, sg * (4.5 + i * .4), 0), m=wh)
for i in range(5): put(f'ball.{i:03}', ball('bl', .12), X, (2 + .3 * i, 9.5 + .2 * (i % 2), .12), m=org)
for i in range(4): put(f'truss_{i}', box('tr', 26, .2, .3), S, (2, -10.5 + i * 7, 8), m=st); lamp(f'arena_light_{i}', S, (0, -10.5 + i * 7, 7.7), 600)
cam(C, (-8, -19, 7), (5, 0, .6), 28)
finish()
