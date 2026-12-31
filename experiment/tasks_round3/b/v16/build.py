import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); J = coll('Jetty'); W = coll('Water'); B = coll('boats_and_buoys'); S = coll('shore')
wat = mat('lake', (.05, .2, .25), .05); deck = mat('decking_larch', (.5, .36, .22)); post = mat('post_tarred', (.08, .06, .05)); rope = mat('rope', (.7, .6, .4)); org = mat('buoy_orange', (.9, .3, .03)); red = mat('hull_red', (.6, .05, .05)); wh = mat('white', (.9, .9, .9)); grn = mat('reed', (.25, .4, .12)); st = mat('galv', (.6, .6, .62), .3, 1); soil = mat('bank', (.3, .25, .15)); old = mat('hull_old_green', (.12, .25, .15))
put('water_surface', box('ws', 40, 40, .1), W, (0, 15, -.1), m=wat); put('bank', box('bank', 40, 6, .5), S, (0, -3.2, -.1), m=soil)
dk = merge('deck_bay', *[box('p', 1.6, .18, .04, off=(0, .1 + i * .2, .62)) for i in range(10)], box('b1', .08, 2, .12, off=(-.7, 1, .54)), box('b2', .08, 2, .12, off=(.7, 1, .54)))
ps = cyl('jpost', .07, 1.9, 12); rl = box('handrail', .05, 2, .07); rp = cyl('ropes', .015, 2, 8, rot=(rad(-90), 0, 0), off=(0, 1, 0))
for i in range(5):
    y = i * 2.
    put('deck_bay' + (f'.{i:03}' if i else ''), dk, J, (0, y, 0), m=deck)
    for sx, n in ((-1, 'L'), (1, 'R')):
        put(f'jpost_{n}{i + 1}', ps, J, (sx * .72, y + 1, -.35), m=post); put(f'rail_{n}{i + 1}', rl, J, (sx * .72, y + 1, 1.55), m=deck); put(f'rope_{n}{i + 1}', rp, J, (sx * .72, y, 1.1), m=rope)
put('swim_ladder', merge('swim_ladder', *[cyl('u', .02, 1.4, 8, off=(0, y, .1)) for y in (-.2, .2)], *[box('r', .03, .4, .03, off=(0, 0, z)) for z in (-.4, -.1, .2, .5)]), J, (-.86, 3, 0), m=st)
put('lifebuoy', ring('lifebuoy', .3, .06, rot=(0, rad(90), 0)), J, (.82, 1, 1.15), m=org)
def hull(n, L, w):
    v = []; f = []
    for y, k in ((-L / 2, .7), (0, 1), (L / 2, .05)): v += [(-w / 2 * k, y, .4), (0, y, 0), (w / 2 * k, y, .4)]
    for i in (0, 3): f += [(i, i + 3, i + 4, i + 1), (i + 1, i + 4, i + 5, i + 2)]
    f += [(0, 1, 2)]; me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); return me
def boat(n, loc, rz, m, L=3.2, w=1.2):
    h = put(n, hull(n, L, w), B, loc, (0, 0, rz), m=m)
    for j, y in enumerate((-.7, .2)): put(f'{n}_thwart{j}', box('th', w * .85, .25, .04), B, (0, y, .3), m=deck, parent=h)
    for sx in (-1, 1): put(f'{n}_oar{"LR"[sx > 0]}', cyl('oar', .025, 2.2, 8, rot=(rad(90), 0, 0), off=(0, 1.1, 0)), B, (sx * .2, 0, .36), m=wh, parent=h)
    return h
boat('rowboat_red', (2.3, 4, -.08), 0, red); boat('rowboat_white', (-2.4, 6.5, -.08), rad(8), wh); boat('rowboat_old', (5.5, 1.6, -.08), rad(70), old)
for i in range(7): put(f'buoy.{i:03}', ball('buoy', .22), B, (-9 + i * 3, 21, .05), m=org)
for i in range(14): put(f'reeds_{i:02}', merge('reeds', *[cyl('r', .015, random.uniform(.8, 1.5), 5, r2=.004, off=(random.uniform(-.3, .3), random.uniform(-.2, .2), .5)) for _ in range(9)]), S, (random.choice((-1, 1)) * random.uniform(3, 14), random.uniform(.2, .9) - .1, -.1), m=grn)
put('sign_board', box('sg', .9, .05, .5), S, (-1.6, -.8, 1.2), m=wh); put('sign_post', cyl('sgp', .04, 1.3, 8), S, (-1.6, -.75, .4), m=post); text('sign_text', 'NO DIVING', S, (-1.6, -.84, 1.4), .13, m=red)
put('bench', merge('bench', box('a', 1.4, .4, .06, off=(0, 0, .85)), box('b', .08, .35, .45, off=(-.55, 0, .62)), box('c', .08, .35, .45, off=(.55, 0, .62))), S, (3, -2, 0), m=deck)
lamp('Sun', S, (5, -5, 10), 3, 'SUN', rot=(rad(40), rad(15), 0)); cam(S, (9, -9, 6), (0, 6, .5), 30)
finish()
