import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); C = coll('Chapel'); W = coll('west_front'); K = coll('zz_construction'); G = coll('Churchyard')
sto = mat('sandstone', (.62, .52, .38)); pla = mat('lime_plaster', (.9, .88, .82)); tr = mat('tracery', (.75, .68, .55)); gb = mat('glass_blue', (.08, .15, .6), .1); gr = mat('glass_ruby', (.6, .04, .08), .1); gy = mat('glass_gold', (.85, .6, .1), .1); oak = mat('oak_door', (.25, .15, .08)); sl = mat('slate', (.18, .2, .24)); lawn = mat('grass', (.13, .3, .08)); gv = mat('gravestone', (.5, .5, .48)); irn = mat('iron', (.04, .04, .045)); yew = mat('yew', (.04, .16, .06)); pat = mat('gravel', (.6, .55, .45))
def prism(n, w, h, peak, t):   # gable wall, thickness along y
    p = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (0, peak), (-w / 2, h)]
    v = [(x, y, z) for y in (0, t) for x, z in p]; f = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [((i + 1) % 5, i, i + 5, (i + 1) % 5 + 5) for i in range(5)]
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); return me
def arch(n, w, h, d):   # pointed-arch cutter, centred on y
    p = [(-w / 2, 0), (w / 2, 0), (w / 2, h - w * .8), (w * .28, h - w * .3), (0, h), (-w * .28, h - w * .3), (-w / 2, h - w * .8)]; k = len(p)
    v = [(x, y, z) for y in (-d / 2, d / 2) for x, z in p]; f = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [((i + 1) % k, i, i + k, (i + 1) % k + k) for i in range(k)]
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); return me
stone = put('front_wall', prism('front_wall', 8, 5.2, 8.6, .5), W, (0, -5, 0), m=sto); plas = put('front_wall_lining', prism('fwl', 7.6, 5, 8.2, .06), W, (0, -4.499, 0), m=pla)
def cutter(n, me, loc, on):
    c = put(n, me, K, loc); c.display_type = 'WIRE'; c.hide_render = True
    for o in on: b = o.modifiers.new('Boolean', 'BOOLEAN'); b.object = c; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
disc = lambda n, r, d: cyl(n, r, d, 40, base=False, rot=(rad(90), 0, 0))
zc = 5.2
cutter('Cylinder.004', disc('Cylinder.004', .9, .9), (0, -4.8, zc), [stone]); cutter('Cylinder.011', cyl('Cylinder.011', 1.1, .3, 40, base=False, rot=(rad(90), 0, 0)), (0, -4.47, zc), [plas])
cutter('cut_door', arch('cut_door', 1.6, 2.9, 2), (0, -4.8, -.05), [stone, plas])
for sx, n in ((-1, 'L'), (1, 'R')):
    cutter('cut_lancet_' + n, arch('cl', .5, 2, 2), (sx * 2.5, -4.8, 1.6), [stone, plas]); put('lancet_glass_' + n, box('lg', .5, .02, 1.95), W, (sx * 2.5, -4.75, 1.6), m=gb)
put('door', arch('door', 1.56, 2.82, .08), W, (0, -4.8, 0), m=oak)
for i in range(2): put(f'door_strap.{i}', box('ds', 1.3, .02, .07), W, (0, -4.86, .6 + i * 1.1), m=irn)
# round window
put('rose_rim', ring('rose_rim', .88, .07, 40, 8, rot=(rad(90), 0, 0)), W, (0, -4.97, zc), m=tr); put('rose_inner_ring', ring('rir', .32, .035, 24, 8, rot=(rad(90), 0, 0)), W, (0, -4.8, zc), m=tr)
for i in range(8): put(f'rose_spoke.{i:03}', box('rsp', .05, .1, .56, off=(0, 0, .6)), W, (0, -4.8, zc), (0, rad(i * 45), 0), m=tr)
put('rose_centre_glass', disc('rcg', .3, .02), W, (0, -4.8, zc), m=gy)
for i in range(8):
    me = bpy.data.meshes.new('petal'); a = [rad(i * 45 + d) for d in (0, 15, 30, 45)]; v = [(r * math.sin(t), 0, r * math.cos(t)) for r in (.32, .87) for t in a]; me.from_pydata(v, [], [(j, j + 1, j + 5, j + 4) for j in range(3)]); put(f'rose_petal.{i:03}', me, W, (0, -4.79, zc), m=(gb, gr)[i % 2])
# rest of the chapel
for sx, n in ((-1, 'N'), (1, 'S')):
    put('side_wall_' + n, box('sw', .5, 11, 5.2), C, (sx * 3.75, 1.001, 0), m=sto)
    for i in range(3): put(f'buttress_{n}{i}', box('bu', .6, .6, 3.8), C, (sx * 4.3, -2.5 + i * 3.4, 0), m=sto)
    L = math.hypot(4.4, 3.74); me = box('roof', L, 12, .15, off=(0, 0, .08)); put('roof_' + n, me, C, (sx * 2.2, 1.15, 6.95), (0, sx * math.atan2(3.74, 4.4), 0), m=sl)
put('back_wall', prism('bw', 8, 5.2, 8.6, .5), C, (0, 6.5, 0), m=sto); put('cross', merge('cross', box('a', .12, .12, 1), box('b', .6, .12, .12, off=(0, 0, .65))), C, (0, -4.75, 8.7), m=sto)
put('ground', box('ground', 30, 34, .1), G, (0, 0, -.1), m=lawn); put('path', box('path', 1.8, 9, .03), G, (0, -9.6, 0), m=pat)
for i in range(10): put(f'headstone.{i:03}', box('hs', .6, .12, random.uniform(.7, 1.1)), G, ((-1 if i % 2 else 1) * (3 + (i // 4) * 1.6 + .2 * (i % 3)), -8 - (i % 4) * 1.6, 0), (rad(random.uniform(-5, 5)), 0, 0), m=gv)
for i, x in enumerate((-9, 9)): put(f'yew_{i}', ball('yew', 1.6, 12, sc=(1, 1, 1.5)), G, (x, -3, 2), m=yew)
for i in range(8): put(f'pew.{i:03}', box('pew', 2.2, .4, .9), C, ((-1.5, 1.5)[i % 2], -1.5 + (i // 2) * 1.3, 0), m=oak)
lamp('Sun', G, (5, -5, 10), 3, 'SUN', rot=(rad(55), rad(15), 0)); cam(G, (5, -19, 5), (0, -4, 4), 32)
finish()
