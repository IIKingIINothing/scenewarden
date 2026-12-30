import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=240)
A = coll('Architecture'); L = coll('Lights'); CA = coll('Carousel A'); CB = coll('Carousel B'); F = coll('Furniture'); T = coll('Trolleys')
floor = mat('Terrazzo', (.55, .54, .5), .3); wall = mat('Wall paint', (.8, .8, .78)); steel = mat('Brushed steel', (.6, .6, .62), .3, 1)
rub = mat('Black rubber', (.02, .02, .02), .8); belt = mat('Belt slat', (.09, .09, .1), .7); blue = mat('Sign blue', (.02, .1, .4)); white = mat('Sign white', (.9, .9, .9), emit=1)
put('Floor', box('Floor', 30, 18, .2, (0, 0, -.1)), A, m=floor)
put('Wall_N', box('Wall_N', 30, .3, 6), A, (0, 9, 0), m=wall); put('Wall_W', box('Wall_W', .3, 18, 6), A, (-15, 0, 0), m=wall); put('Wall_E', box('Wall_E', .3, 18, 6), A, (15, 0, 0), m=wall)
for i in range(10): put(f'Column_{i+1:02}', cyl('Column', .3, 6, 20), A, (-13.5 + 3 * (i % 5) * 2.25, -8 if i < 5 else 7.5, 0), m=wall)
pm = mat('Panel', (1, 1, .95), emit=4)
for i in range(12): put(f'CeilingPanel_{i+1:02}', box('Panel', 2.4, .6, .08), L, (-12 + 4.8 * (i % 6), -3.5 + 7 * (i // 6), 5.8), m=pm)
for i in range(4): lamp(f'Area_{i+1}', L, (-9 + 6 * i, 0, 5.5), 300)
def oval(rx, ry, n=48, z=0):
    st = 2.6; pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; x = rx * math.cos(a); y = ry * math.sin(a)
        pts.append((x + (st if x > 1e-6 else -st if x < -1e-6 else 0), y, z))
    return pts
loop = curve('BezierCircle.003', oval(1.7, 1.7), True, .06); loop.materials.append(rub); loop.use_path = True; loop.path_duration = 240
loop.eval_time = 0; loop.keyframe_insert('eval_time', frame=1); loop.eval_time = 240; loop.keyframe_insert('eval_time', frame=241)
for k in curves_of(loop)[0].keyframe_points: k.interpolation = 'LINEAR'
cols = [mat(f'Case {n}', c, .4) for n, c in (('red', (.5, .03, .03)), ('navy', (.02, .05, .25)), ('grey', (.25, .25, .27)), ('olive', (.15, .18, .05)), ('sand', (.6, .45, .25)))]
for tag, C, x0 in (('A', CA, -7), ('B', CB, 7)):
    root = empty(f'Carousel_{tag}', C, (x0, 0, 0), size=1)
    def skirt(r, h0, h1):
        p = oval(r, r); n = len(p); me = bpy.data.meshes.new('Skirt')
        me.from_pydata([(a, b, h0) for a, b, _ in p] + [(a, b, h1) for a, b, _ in p], [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]); return me
    put(f'Skirt_{tag}', skirt(1.62, 0, .5), C, m=steel, parent=root)
    put(f'Island_{tag}', skirt(.75, .5, .9), C, m=steel, parent=root)
    bump = put(f'Bumper_{tag}', loop, C, (0, 0, .28), parent=root)
    sl = put(f'Slats_{tag}', box('Slat', .27, .8, .03, (.14, .5, .25)), C, (0, 0, .28), parent=root, m=belt)
    ar = sl.modifiers.new('Array', 'ARRAY'); ar.fit_type = 'FIXED_COUNT'; ar.count = 71; ar.use_relative_offset = False; ar.use_constant_offset = True; ar.constant_offset_displace = (.295, 0, 0)
    cu = sl.modifiers.new('Curve', 'CURVE'); cu.object = bump; cu.deform_axis = 'POS_X'
    for i in range(9):
        w_, h_ = random.uniform(.45, .7), random.uniform(.3, .42)
        bag = put(f'Suitcase_{tag}{i+1}', box('Suitcase', w_, h_, .24), C, (0, .5, .27), (0, 0, random.uniform(-.3, .3)), random.choice(cols))
        put(f'Handle_{tag}{i+1}', box('Handle', .16, .03, .04, (0, h_ / 2 + .015, .12)), C, m=rub, parent=bag)
        c = bag.constraints.new('FOLLOW_PATH'); c.target = bump; c.use_curve_follow = True; c.forward_axis = 'FORWARD_X'; c.up_axis = 'UP_Z'; c.offset = -i * 11
    put(f'SignBoard_{tag}', box('SignBoard', 1.6, .12, .8), C, (0, 0, 2.6), m=blue, parent=root)
    put(f'SignPost_{tag}', cyl('SignPost', .05, 1.75), C, (0, 0, .88), m=steel, parent=root)
    text(f'SignText_{tag}', tag, C, (0, -.08, 2.75), .6, m=white, parent=root)
for i in range(10):
    b = put(f'Bench_{i+1:02}', box('BenchSeat', 1.8, .5, .06, (0, 0, .45)), F, (-12 + 6 * (i % 5), -6.5 + .8 * (i // 5), 0), m=blue)
    for k in (-1, 1): put(f'BenchLeg_{i+1:02}{"LR"[k>0]}', box('BenchLeg', .06, .45, .42), F, (.75 * k, 0, 0), m=steel, parent=b)
for i in range(7):
    t = put(f'Trolley_{i+1:02}', box('TrolleyBase', .6, .95, .05, (0, 0, .15)), T, (-13.8, -5 + .5 * i, 0), (0, 0, rad(90)), steel)
    put(f'TrolleyGrip_{i+1:02}', box('TrolleyGrip', .6, .04, .04), T, (0, -.45, 1), m=rub, parent=t)
    put(f'TrolleyFrame_{i+1:02}', box('TrolleyFrame', .5, .03, .85), T, (0, -.45, .17), m=steel, parent=t)
cam(L, (0, -16, 7), (0, 0, .5), 28); finish()
