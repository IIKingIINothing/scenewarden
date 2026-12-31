import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); F = coll('Fountain'); P = coll('Plaza'); X = coll('people_stuff')
wat = mat('water', (.1, .35, .45), .05); jm = mat('jet_water', (.75, .9, .97), .05); sp = mat('spray', (.95, .98, 1), .3); sto = mat('granite', (.42, .42, .44)); br = mat('bronze', (.35, .22, .1), .35, 1); pv = mat('paving', (.6, .56, .5)); wood = mat('bench_wood', (.45, .3, .16)); gn = mat('leaf', (.1, .33, .08)); tr = mat('bark', (.2, .13, .08)); blk = mat('iron', (.04, .04, .045)); lt = mat('lamp_glass', (1, .9, .65))
put('paving', box('pav', 24, 16, .1), P, (0, 0, -.1), m=pv)
for n, x, y, w, d in (('rim_front', 0, -1.6, 11, .4), ('rim_back', 0, 1.6, 11, .4), ('rim_left', -5.3, 0, .4, 2.8), ('rim_right', 5.3, 0, .4, 2.8)): put(n, box(n, w, d, .5), F, (x, y, 0), m=sto)
put('pool_water', box('pw', 10.2, 2.8, .35), F, (0, 0, 0), m=wat)
jet = cyl('jet', .035, 1, 12, r2=.075); spray = merge('spray', *[ball('d', .05, 8, off=(.11 * math.cos(a), .11 * math.sin(a), .02 * (i % 2))) for i, a in enumerate(k * math.pi / 4 for k in range(8))], ball('c', .1, 10))
Hx = [-4.2 + i * 1.4 for i in range(7)]; order = [3, 0, 5, 1, 6, 2, 4]; act = None; jets = {}
for n, i in enumerate(order):
    put('nozzle' + (f'.{n:03}' if n else ''), cyl('nz', .06, .14, 12, r2=.045), F, (Hx[i], 0, .33), m=br)
    j = put('jet' + (f'.{n:03}' if n else ''), jet, F, (Hx[i], 0, .47), m=jm); jets[n] = (i, j)
    if act is None:
        key(j, 'scale', {1: .9, 13: 1.5, 25: .7, 37: 1.1, 49: .9}, 2, name='jet_pulse'); act = j.animation_data.action; act.use_fake_user = True; j.animation_data.action = None
    ad = j.animation_data or j.animation_data_create(); t = ad.nla_tracks.new(); t.name = 'pulse'
    q = t.strips.new('jet_pulse', 1, act); q.action_slot = act.slots[0]; q.frame_start = 1 - 5 * i; q.repeat = 5; q.extrapolation = 'HOLD'
    k = put('spray_top' + (f'.{n:03}' if n else ''), spray, F, (Hx[i], 0, .47), m=sp); drive(k, 'location', 'base + h', 2, base=(j, 'location[2]'), h=(j, 'scale[2]'))
for i in range(6): put(f'pool_light.{i:03}', cyl('pl', .12, .05, 16), F, (-3.5 + i * 1.4, -.9, .33), m=lt)
be = merge('bench', box('a', 1.6, .45, .07, off=(0, 0, .45)), box('b', .08, .4, .42, off=(-.65, 0, .21)), box('c', .08, .4, .42, off=(.65, 0, .21)))
for i, (x, y, r) in enumerate([(-4, -4, 0), (0, -4, 0), (4, -4, 0), (-4, 4, 180), (0, 4, 180), (4, 4, 180)]): put(f'bench.{i:03}', be, P, (x, y, 0), (0, 0, rad(r)), m=wood)
for i, (x, y) in enumerate([(-8, -5), (8, -5), (-8, 5), (8, 5)]):
    put(f'tree_{i}_trunk', cyl('tk', .12, 2, 8, r2=.08), P, (x, y, 0), m=tr); put(f'tree_{i}_crown', ball('cr', 1.1, 12), P, (x, y, 2.8), m=gn)
    put(f'lamp_post.{i:03}', cyl('lp', .05, 3, 8), P, (x * .8, y, 0), m=blk); put(f'lamp_globe.{i:03}', ball('lg', .18, 12), P, (x * .8, y, 3.1), m=lt)
for i in range(7): put(f'pigeon_{i}', ball('pg', .09, 8, sc=(.8, 1.5, .9)), X, (-2 + random.uniform(-1.5, 1.5), -5.5 + random.uniform(-.6, .6), .09), (0, 0, random.uniform(0, 6)), m=sto)
put('litter_bin', cyl('lb', .22, .8), X, (6, -4, 0), m=blk); lamp('Sun', P, (5, -5, 10), 3, 'SUN', rot=(rad(45), rad(20), 0)); cam(P, (2, -12, 4), (0, 0, .8), 32)
finish()
