import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=120); g = coll('Ground'); yd = coll('Yard'); tr = coll('Lorries'); ms = coll('misc')
asp, navy, green, cast, grey, red, blue, tyre, yel, gl = mat('asphalt', (.08, .08, .085), .95), mat('box navy', (.03, .08, .25), .6), mat('door navy', (.03, .08, .25), .6), mat('castings', (.25, .25, .25), .4, .8), mat('conc barrier', (.5, .5, .48), .9), mat('cab red', (.6, .03, .03), .3), mat('cab blue', (.04, .15, .5), .3), mat('tyre', (.02, .02, .02), .9), mat('line yellow', (.8, .6, .05)), mat('cab glass', (.05, .08, .1), .05)
put('apron', box('apron', 60, 40, .2, (0, 0, -.1)), g, m=asp)
for i in range(7): put(f'bay_line.{i:03}', box('line', .12, 7, .01), g, (-12 + 4 * i, 8, 0), m=yel)
lib = bpy.data.collections.new('LIB_cont_20ft'); lib.use_fake_user = True
put('c20_body', merge('c20', box('a', 5.9, 2.35, 2.4, (-.05, 0, 1.25)), *[box('r', .08, 2.42, 2.3, (x, 0, 1.25)) for x in [-2.6 + .4 * k for k in range(13)]]), lib, m=navy)
many('c20_casting', box('cc', .18, .16, .12, base=False), lib, [(x, y, z) for x in (-2.95, 2.95) for y in (-1.14, 1.14) for z in (.06, 2.53)], cast)
for n, y in (('L', .59), ('R', -.59)): put('c20_door_' + n, box('c20_door_' + n, .06, 1.15, 2.3), lib, (2.95, y, .1), m=green)
def inst(name, loc, rz=0, parent=None):
    o = empty(name, yd, loc, (0, 0, rz), parent); o.instance_type = 'COLLECTION'; o.instance_collection = lib; return o
n = 0
for x in (-10, -6, -2, 2):
    for z in (0, 2.59):
        inst('cont_20' + (f'.{n:03}' if n else ''), (x, 8, z), rad(-90)); n += 1
def lorry(tag, loc, m):
    r = put(f'trailer_{tag}', merge('tl', box('a', 6.4, 2.3, .2, (0, 0, 1.05)), box('b', 6.2, .3, .3, (0, .5, .8)), box('c', 6.2, .3, .3, (0, -.5, .8))), tr, loc, m=cast)
    put(f'cab_{tag}', box('cab', 2, 2.4, 2.5), tr, (-4.6, 0, .5), parent=r, m=m); put(f'windscreen_{tag}', box('ws', .04, 2.1, .9), tr, (-5.62, 0, 1.8), parent=r, m=gl)
    w = cyl('wheel', .5, .32, 20, base=False, rot=(rad(90), 0, 0)); many(f'wheel_{tag}', w, tr, [(x, y, .5) for x in (-4.7, 1.2, 2.4) for y in (-1.05, 1.05)], tyre)
    for o in list(bpy.data.objects):
        if o.name.startswith(f'wheel_{tag}'): o.parent = r
    return r
r1 = lorry('red', (4, -3, 0), red); inst('cont_20.008', (0, 0, 1.16), parent=r1)
r2 = lorry('blue', (-9, -8, 0), blue); inst('cont_20.009', (0, 0, 1.16), parent=r2)
key(r1, 'location', {1: 4, 45: 4, 110: -14}, 0)
inst('cont_20.010', (12, 9, 0), rad(-90))
many('barrier', box('bar', 2, .4, .8), ms, [(14, -10 + 2.5 * i, 0) for i in range(5)], grey); many('cone', cyl('cone', .18, .6, 12, r2=.03), ms, [(8, 3, 0), (8.8, 3.1, 0), (9.5, 2.8, 0)], red); put('gatehouse', box('gh', 3, 3, 2.8), ms, (15, 12, 0), m=grey)
lamp('Sun', g, (0, 0, 30), 3, 'SUN', rot=(rad(35), rad(15), 0)); cam(g, (20, -22, 12), (0, 1, 1)); finish()
