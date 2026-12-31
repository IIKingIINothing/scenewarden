import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); P = coll('Pitch'); G = coll('Goals'); T = coll('Training kit'); H = coll('helpers'); X = coll('surroundings')
gra = mat('turf', (.08, .3, .06)); ln = mat('line_white', (.9, .9, .9)); wh = mat('goal_paint', (.95, .95, .95), .3); net = mat('net_cord', (.8, .85, .9)); org = mat('cone_orange', (.95, .3, .02)); blk = mat('black', (.03, .03, .03)); bl = mat('hoarding_blue', (.05, .12, .5)); ye = mat('bib_yellow', (.9, .8, .05)); st = mat('steel', (.55, .56, .58), .35, 1); rd = mat('flag_red', (.8, .05, .05))
put('turf', box('turf', 40, 60, .1), P, (0, 0, -.1), m=gra)
def strip(n, x, y, w, l): put(n, box('line', w, l, .004), P, (x, y, 0), m=ln)
strip('touchline_E', 14, 0, .1, 40); strip('touchline_W', -14, 0, .1, 40); strip('goalline_N', 0, 20, 28, .1); strip('goalline_S', 0, -20, 28, .1); strip('halfway', 0, 0, 28, .1)
put('centre_circle', ring('cc', 4, .05, 48, 4), P, (0, 0, 0), m=ln, sc=(1, 1, .05))
for n, y0, sg in (('N', 20, 1), ('S', -20, -1)):
    for sx, k in ((-1, 'L'), (1, 'R')):
        put(f'goal_{n}_post{k}', cyl('gp', .06, 2.1, 12), G, (sx * 2.5, y0, 0), m=wh); put(f'goal_{n}_side{k}', box('gs', .06, 1.4, .06, off=(0, sg * .7, .03)), G, (sx * 2.5, y0, 0), m=wh)
        put(f'goal_{n}_stay{k}', cyl('gst', .025, 1, 8, rot=(rad(-sg * 33.7), 0, 0)), G, (sx * 2.5, y0 + sg * .72, 1.02), m=wh, sc=(1, 1, .9))
    put(f'goal_{n}_bar', cyl('gb', .06, 5.12, 12, base=False, rot=(0, rad(90), 0)), G, (0, y0, 2.1), m=wh); put(f'goal_{n}_backbar', box('gbb', 5, .06, .06), G, (0, y0 + sg * 1.4, 0), m=wh)
    # net: a grid running back from the bar and down to the ground
    nx, nz = 20, 12; v = []; f = []
    for j in range(nz + 1):
        t = j / nz
        y, z = (sg * .6 * t / .3, 2.05) if t < .3 else (sg * (.6 + .75 * (t - .3) / .7), 2.05 * (1 - (t - .3) / .7) + .02)
        for i in range(nx + 1): v.append((-2.45 + 4.9 * i / nx, y, z))
    for j in range(nz):
        for i in range(nx): a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new('net'); me.from_pydata(v, [], f)
    o = put(f'goal_{n}_net', me, G, (0, y0, 0), m=net)
    pts = {'top_L': (-2.45, .6, 2.05), 'top_R': (2.45, .6, 2.05), 'mid': (0, 1.0, 1.1)}
    es = {}
    for k, (x, y, z) in pts.items(): es[k] = empty(f'hk_{n}_{k}', H, (x, y0 + sg * y, z), size=.15, kind='SPHERE')
    bpy.context.view_layer.update()
    for k, e in es.items():
        g = o.vertex_groups.new(name='pull_' + k); p = pts[k]
        for i, q in enumerate(v):
            d = (Vector(q) - Vector((p[0], sg * p[1], p[2]))).length; r = 1.9 if k == 'mid' else 1.3
            if d < r: g.add([i], (1 - d / r) ** .7, 'REPLACE')
        h = o.modifiers.new('Hook-' + k, 'HOOK'); h.object = e; h.vertex_group = g.name
    w = o.modifiers.new('Wireframe', 'WIREFRAME'); w.thickness = .012
    for k, d in (('top_L', (-.02, .12, .08)), ('top_R', (.02, .12, .08))): es[k].location += Vector((d[0], sg * d[1], d[2]))
    b = es['mid'].location.y; key(es['mid'], 'location', {1: b, 30: b + sg * .3, 60: b + sg * .05, 90: b + sg * .25, 120: b}, 1, name=f'net_sway_{n}')
for i, (x, y) in enumerate([(-14, -20), (14, -20), (-14, 20), (14, 20)]): put(f'corner_pole.{i:03}', cyl('cp', .02, 1.5, 8), P, (x, y, 0), m=ln); put(f'corner_flag.{i:03}', box('cf', .4, .02, .28, off=(.2, 0, 1.2)), P, (x, y, 0), m=rd)
for i in range(12): put(f'cone.{i:03}', cyl('cone', .14, .3, 14, r2=.03), T, (-6 + (i % 2) * 1.2, -9 + i * 1.5, 0), m=org)
for i in range(6): put(f'ball.{i:03}', ball('ball', .11), T, (3 + .3 * (i % 3), 6 + .3 * (i // 3), .11), m=ln)
for i in range(8): put(f'hoarding_{i}', box('hd', 4, .06, .8), X, (-16 + i * 4.3, 25, 0), m=(bl, ye)[i % 2])
for i, (x, y) in enumerate([(-17, -18), (17, -18), (-17, 18), (17, 18)]):
    put(f'mast_{i}', cyl('mast', .12, 9, 10), X, (x, y, 0), m=st); put(f'mast_head_{i}', box('mh', 1.6, .3, .6), X, (x, y, 9), m=blk); lamp(f'flood_{i}', X, (x, y, 8.8), 800)
put('team_bench', box('tb', 5, .5, .45), X, (17, 0, 0), m=blk)
for i in range(5): put(f'bib_{i}', box('bib', .4, .3, .02), T, (15.2 + i * .8, 0, .45), m=ye)
cam(X, (20, -32, 14), (0, 4, 0), 35)
finish()
