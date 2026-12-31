import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); P = coll('Pool'); T = coll('inflatables'); X = coll('poolside')
wat = mat('pool_water', (.1, .5, .65), .05); til = mat('tiles', (.8, .85, .88)); dk = mat('deck_stone', (.7, .63, .52)); ye = mat('vinyl_yellow', (.95, .75, .05), .25); org = mat('vinyl_orange', (.95, .35, .03), .25); blk = mat('black', (.02, .02, .02)); wh = mat('white', (.93, .93, .93)); pk = mat('vinyl_pink', (.95, .35, .55), .25); bl = mat('towel_blue', (.1, .25, .65)); gn = mat('palm', (.1, .4, .1)); wood = mat('teak', (.45, .3, .17)); st = mat('chrome', (.7, .7, .72), .2, 1)
put('pool_water', box('pw', 10, 6, .1), P, (0, 0, -.1), m=wat)
for n, x, y, w, d in (('coping_front', 0, -3.2, 10.8, .4), ('coping_back', 0, 3.2, 10.8, .4), ('coping_left', -5.2, 0, .4, 6), ('coping_right', 5.2, 0, .4, 6)): put(n, box(n, w, d, .2), P, (x, y, -.1), m=til)
put('deck_front', box('df', 16, 4, .15), P, (0, -5.4, -.1), m=dk); put('deck_back', box('db', 16, 4, .15), P, (0, 5.4, -.1), m=dk)
def duck(n, k):
    a = ball('b', .5, 24, off=(0, 0, .3), sc=(.85, 1.1, .7)); b = ball('h', .27, 20, off=(0, -.42, .85)); t = cyl('t', .2, .35, 14, r2=.03, off=(0, .6, .5), rot=(rad(-50), 0, 0))
    q = bpy.data.meshes.new('q'); y0, y1 = -.62, -.9
    q.from_pydata([(-.14, y0, .74), (.14, y0, .74), (.14, y0, .86), (-.14, y0, .86), (-.09, y1, .775), (.09, y1, .775), (.09, y1, .825), (-.09, y1, .825)], [], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    e = merge('e', ball('e1', .035, 8, off=(-.13, -.63, .95)), ball('e2', .035, 8, off=(.13, -.63, .95)))
    na, nb = len(a.polygons) + len(b.polygons) + len(t.polygons), len(q.polygons); me = merge(n, a, b, t, q, e); me.transform(Matrix.Scale(k, 4))
    for m in (ye, org, blk): me.materials.append(m)
    for p in me.polygons: p.material_index = 0 if p.index < na else 1 if p.index < na + nb else 2
    return me
def keys(o, k, shape):
    o.shape_key_add(name='Basis', from_mix=False); q = o.shape_key_add(name='squeeze', from_mix=False); r = o.shape_key_add(name='nod', from_mix=False)
    for a, b, c in zip(o.data.vertices, q.data, r.data):
        x, y, z = a.co / k; head = z > .56 and y < -.14
        b.co = Vector((x, y - .04, z - .16) if head else (x * 1.12, y * 1.08, z * .72)) * k
        c.co = Vector((x, y - .05, z - .1) if head else (x, y, z)) * k
    kk = o.data.shape_keys; kk.name = shape
    return kk
big = put('duck_big', duck('duck_big', 1.5), T, (.6, -.4, -.12), (0, 0, rad(28)), ); kb = keys(big, 1.5, 'Key.duck_big')
for f, v in {1: 0, 20: 0, 35: 1, 50: 0, 120: 0}.items(): kb.key_blocks['squeeze'].value = v; kb.key_blocks['squeeze'].keyframe_insert('value', frame=f)
for f, v in {1: 0, 60: 0, 75: 1, 90: 0}.items(): kb.key_blocks['nod'].value = v; kb.key_blocks['nod'].keyframe_insert('value', frame=f)
small = duck('duck_small', .5)
for i, (x, y, r) in enumerate([(-1.6, .9, 10), (-2.4, 1.3, 40), (-3, .4, -20), (3.2, 1.5, 100)]): put(f'duck_small.{i:03}', small, T, (x, y, -.04), (0, 0, rad(r)))
put('ring_pink', ring('rp', .5, .16, 32, 12), T, (-3.4, -1.6, .05), m=pk); put('ring_white', ring('rw', .5, .16, 32, 12), T, (3.4, -1.7, .05), m=wh); put('lilo', box('lilo', .8, 1.9, .14), T, (2.8, .2, 0), (0, 0, rad(70)), m=pk)
for i in range(3): put(f'beach_ball.{i:03}', ball('bb', .2, 16), T, (-.8 + i * 1.1, 2.2 - .3 * i, .12), m=(pk, wh, bl)[i])
for i in range(4):
    x = -5.4 + i * 3.4; put(f'lounger.{i:03}', merge('lo', box('a', .65, 1.3, .08, off=(0, -.3, .3)), box('b', .65, .7, .08, off=(0, .62, .5), ), *[box('l', .05, .05, .3, off=(q, w, .15)) for q in (-.28, .28) for w in (-.8, .3)]), X, (x, 5.2, .05), m=wood); put(f'towel.{i:03}', box('tw', .55, .9, .02), X, (x, 4.9, .39), m=(bl, wh)[i % 2])
for i in range(3): x = -3.7 + i * 3.4; put(f'parasol_pole.{i:03}', cyl('pp', .03, 2.3, 8), X, (x, 5.6, .05), m=st); put(f'parasol_top.{i:03}', cyl('pt', 1.1, .4, 12, r2=.05), X, (x, 5.6, 2.1), m=(wh, pk, wh)[i])
for i in range(4): x = -7 + i * 4.6; put(f'palm_pot.{i:03}', cyl('pot', .25, .4, 14, r2=.32), X, (x, -6.6, .05), m=dk); put(f'palm_leaf.{i:03}', ball('pl', .4, 10, sc=(1, 1, 1.6)), X, (x, -6.6, 1), m=gn)
put('ladder', merge('ladder', *[cyl('u', .02, 1.1, 8, off=(x, 0, .1)) for x in (-.22, .22)], *[box('r', .44, .04, .03, off=(0, 0, z)) for z in (-.3, 0, .3)]), P, (4, 2.95, 0), m=st)
for i in range(4): put(f'flipflop.{i:03}', box('ff', .1, .25, .02), X, (-4 + i * .16 + (i // 2) * 1.2, -4.2, .05), m=(bl, pk)[i // 2])
lamp('Sun', P, (5, -5, 10), 3, 'SUN', rot=(rad(45), rad(20), 0)); cam(P, (3.5, -9, 4), (0, 0, .4), 34)
finish()
