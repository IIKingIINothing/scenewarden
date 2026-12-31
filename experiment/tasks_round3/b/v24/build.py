import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); R = coll('Playroom'); G = coll('presents'); T = coll('toys'); X = coll('party')
wall = mat('wallpaper', (.75, .8, .85)); fl = mat('floorboards', (.5, .34, .2)); rug = mat('rug', (.7, .6, .5)); rr = mat('ribbon_red', (.75, .03, .05), .3); r2 = mat('ribbon_red.003', (.75, .03, .05), .3); pw = mat('paper_white_dots', (.93, .92, .88)); pg = mat('paper_green', (.1, .4, .18)); pb = mat('paper_blue', (.12, .25, .6)); ins = mat('card_inside', (.6, .47, .33)); br = mat('teddy_brown', (.4, .22, .1)); blk = mat('black', (.02, .02, .02)); ye = mat('yellow', (.95, .75, .05)); wd = mat('wood', (.6, .4, .22)); wh = mat('white', (.93, .93, .93))
put('floor', box('floor', 6, 5, .1), R, (0, 0, -.1), m=fl); put('wall', box('wall', 6, .1, 2.7), R, (0, 2.5, 0), m=wall); put('rug', cyl('rug', 1.6, .02, 40), R, (0, 0, 0), m=rug); put('skirting', box('sk', 6, .03, .12), R, (0, 2.44, 0), m=wh)
def bow(n, k=1.):
    a = ring('l', .09, .025, 20, 6, rot=(rad(65), 0, rad(25)), off=(-.09, 0, .07)); b = ring('r', .09, .025, 20, 6, rot=(rad(65), 0, rad(-25)), off=(.09, 0, .07)); c = ball('k', .04, 10, off=(0, 0, .03)); me = merge(n, a, b, c); me.transform(Matrix.Scale(k, 4)); return me
def cross(n, x, y, z, w=.06, top=True):   # ribbon bands round a box
    e = .006; p = [box('a', w, .004, z, off=(0, s_ * (y / 2 + .002), z / 2)) for s_ in (-1, 1)] + [box('b', .004, w, z, off=(s_ * (x / 2 + .002), 0, z / 2)) for s_ in (-1, 1)]
    if top: p += [box('c', w, y + .008, .004, off=(0, 0, z + .002)), box('d', x + .008, w, .004, off=(0, 0, z + .003))]
    return merge(n, *p)
def present(n, loc, sz, rz, paper, rib):
    b = put(n, box(n, *sz), G, loc, (0, 0, rad(rz)), m=paper); put(n + '_ribbon', cross('rb', *sz), G, m=rib, parent=b); put(n + '_bow', bow('bw', .8), G, (0, 0, sz[2]), m=rib, parent=b); return b
# big present: a closed version until frame 59, an opened version from frame 60
BX, BY, BZ = .8, .8, .6; P0 = (.1, -.1, .02)
big = put('gift_big', box('gb', BX, BY, BZ), G, P0, (0, 0, rad(12)), m=pw)
shut = [big, put('gift_big_lid', box('gl', BX + .04, BY + .04, .12), G, (0, 0, BZ), m=pw, parent=big), put('gift_big_ribbon', cross('gr', BX, BY, BZ, .08, False), G, m=rr, parent=big),
        put('gift_big_ribbon_lid', merge('grl', cross('x', BX + .04, BY + .04, .12, .08)), G, (0, 0, BZ), m=rr, parent=big), put('gift_big_bow', bow('gbw', 1.5), G, (0, 0, BZ + .124), m=rr, parent=big)]
walls = merge('open', *[box('w', BX, .02, BZ, off=(0, y, BZ / 2)) for y in (-BY / 2 + .01, BY / 2 - .01)], *[box('w', .02, BY - .04, BZ, off=(x, 0, BZ / 2)) for x in (-BX / 2 + .01, BX / 2 - .01)])
op = put('Cube.027', walls, G, P0, (0, 0, rad(12)), m=pw); lid = put('Cube.028', box('ol', BX + .04, BY + .04, .12), G, (-1.05, -.35, .02), (0, 0, rad(-20)), m=pw)
opened = [op, put('Cube.029', box('fl', BX - .04, BY - .04, .02), G, m=ins, parent=op), lid, put('Cube.031', cross('or', BX, BY, BZ, .08, False), G, m=r2, parent=op), put('Cube.032', cross('olr', BX + .04, BY + .04, .12, .08), G, m=r2, parent=lid), put('Cube.034', bow('ob', 1.5), G, (0, 0, .124), m=r2, parent=lid)]
ted = empty('teddy', G, (.1, -.1, .1), (0, 0, rad(12))); opened += [put('teddy_body', ball('tb', .2, 16, off=(0, 0, .25), sc=(1, .8, 1.2)), G, m=br, parent=ted), put('teddy_head', merge('th', ball('a', .16, 16, off=(0, 0, .68)), ball('b', .06, 10, off=(-.12, 0, .82)), ball('c', .06, 10, off=(.12, 0, .82))), G, m=br, parent=ted), put('teddy_eyes', merge('te', ball('a', .02, 8, off=(-.05, -.15, .71)), ball('b', .02, 8, off=(.05, -.15, .71)), ball('c', .025, 8, off=(0, -.16, .66))), G, m=blk, parent=ted)]
for grp, a, b in ((shut, False, True), (opened, True, False)):
    for o in grp:
        for p in ('hide_viewport', 'hide_render'): key(o, p, {1: a, 60: b})
        for fc in curves_of(o):
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
present('gift_a', (1.35, .5, .02), (.45, .35, .3), -15, pg, rr); present('gift_b', (-1.1, .9, 0), (.5, .5, .25), 30, pb, rr); present('gift_c', (-1.1, .9, .25 + .2), (.3, .3, .2), 10, pg, r2).location.z = .47; present('gift_d', (1.9, -.4, 0), (.3, .3, .4), 5, pb, r2)
bpy.data.objects['gift_c'].location = (-1.75, .55, 0)
for i in range(8): put(f'letter_block.{i:03}', box('lb', .1, .1, .1), T, (1.1 + (i % 4) * .13, -1.5 - (i // 4) * .15, 0), (0, 0, i), m=(ye, pg, pb, wd)[i % 4])
put('drum', cyl('drum', .16, .2, 24), T, (-1.9, -1.2, 0), m=pb); put('drum_skin', cyl('ds', .155, .01, 24), T, (-1.9, -1.2, .2), m=wh)
for i in range(2): put(f'drum_stick.{i}', cyl('dk', .01, .3, 8, rot=(0, rad(90), 0)), T, (-2 + i * .02, -1.25 + i * .1, .222), m=wd)
for i in range(6): put(f'party_flag.{i:03}', cyl('pf', .13, .01, 3, rot=(rad(90), 0, 0)), X, (-2 + i * .8, 2.4, 2.1), m=(rr, ye, pb)[i % 3])
put('flag_string', cyl('fs', .004, 5, 6, base=False, rot=(0, rad(90), 0)), X, (0, 2.41, 2.24), m=wh); put('toy_hat', cyl('hat', .1, .22, 16, r2=.005), X, (.9, -.95, .02), m=ye)
lamp('ceiling', R, (0, 0, 2.6), 90); cam(R, (1.8, -4.4, 2.3), (0, 0, .35), 32)
finish()
