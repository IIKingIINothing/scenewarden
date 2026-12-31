import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=120); r = coll('Lab room'); t = coll('Test rigs'); q = coll('equipment')
hall(r, 9, 6, 3.4)
rub, st, red, wh, blue, bk = mat('EPDM', (.03, .03, .03), .7), mat('zinc plate', (.6, .6, .55), .4, .9), mat('frame red', (.55, .05, .04)), mat('lab white', (.8, .8, .78)), mat('instr blue', (.08, .2, .45)), mat('screen', (.01, .02, .03), .1)
def bellows(name):
    """plate 400 x 400 x 30 with a corrugated sleeve on top, one mesh"""
    p = box('p', .4, .4, .03); v = [tuple(x.co) for x in p.vertices]; f = [tuple(x.vertices) for x in p.polygons]; bpy.data.meshes.remove(p)
    n = 24; k = 13; b0 = len(v)
    for j in range(k):
        for i in range(n):
            a = math.tau * i / n; R = .15 if j % 2 else .115; v.append((R * math.cos(a), R * math.sin(a), .03 + .5 * j / (k - 1)))
    for j in range(k - 1):
        for i in range(n): f.append((b0 + j * n + i, b0 + j * n + (i + 1) % n, b0 + (j + 1) * n + (i + 1) % n, b0 + (j + 1) * n + i))
    f.append(tuple(b0 + (k - 1) * n + i for i in range(n))); me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); return me
for i, x in enumerate((-2.6, 0, 2.6)):
    o = put(f'air_spring_{i+1}', bellows(f'AS{i+1}'), t, (x, .8, .1), m=rub); o.data.materials.append(st)
    for p in o.data.polygons[:6]: p.material_index = 1
    put(f'seismic_block_{i+1}', box('blk', 1.4, 1.2, .1), t, (x, .8, 0), m=wh)
    o.shape_key_add(name='Basis'); kb = o.shape_key_add(name='squash'); kb.value = 0
    for v in kb.data:
        if v.co.z > .031: v.co.z = .03 + (v.co.z - .03) * .55; v.co.x *= 1.12; v.co.y *= 1.12
    f0 = 25 + 10 * i
    for f, a in ((1, 0), (f0, 0), (f0 + 25, 1), (f0 + 50, 0)): kb.value = a; kb.keyframe_insert('value', frame=f)
    L = put(f'load_plate_{i+1}', box('lp', .5, .5, .04), t, (x, .8, .63), m=st)
    key(L, 'location', {1: .63, f0: .63, f0 + 25: .63 - .225, f0 + 50: .63}, 2)
    put('weight' + (f'.{i:03}' if i else ''), cyl('wt', .16, .2, 24), t, (0, 0, .04), parent=L, m=blue)
    many(f'post_{i+1}', box('post', .06, .06, 1.8), t, [(x - .6, .8, .1), (x + .6, .8, .1)], red); put(f'crosshead_{i+1}', box('ch', 1.3, .1, .12), t, (x, .8, 1.9), m=red)
    put(f'gauge_{i+1}', cyl('gg', .09, .05, 20, base=False, rot=(rad(90), 0, 0)), t, (x + .6, .74, 1.4), m=wh)
put('bench', merge('bn', box('a', 5, .7, .05, (0, 0, .85)), *[box('l', .06, .06, .83, (a, c, .415)) for a in (-2.4, 2.4) for c in (-.3, .3)]), q, (0, -1.6, 0), m=wh)
for i, x in enumerate((-1.8, 0, 1.8)):
    put(f'scope{i or ""}', box('sc', .4, .25, .28), q, (x, -1.6, .875), m=blue); put(f'scope_screen{i or ""}', box('ss', .24, .01, .18), q, (x - .05, -1.73, .92), m=bk)
many('Cylinder', cyl('gasbt', .11, 1.4, 16), q, [(-4.2, 2.6, 0), (-3.9, 2.6, 0)], red, first=3); many('stool', merge('stl', cyl('a', .17, .05, off=(0, 0, .6)), cyl('b', .03, .6)), q, [(-1, -2.4, 0), (1.1, -2.3, 0)], bk)
text('Text.002', 'SPRING TEST', r, (0, 2.98, 2.7), .25, m=blue); lamp('strip1', r, (-2, 0, 3.2), 120, 'AREA'); lamp('strip2', r, (2, 0, 3.2), 120, 'AREA')
cam(r, (4.5, -5.5, 2.6), (0, .5, .7)); finish()
