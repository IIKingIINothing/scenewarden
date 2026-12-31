import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(.1); s.unit_settings.length_unit = 'CENTIMETERS'   # 1 unit = 10 cm
C = coll('castle'); T = coll('toys'); R = coll('room')
gr = mat('brick_grey', (.5, .5, .52)); rd = mat('brick_red', (.75, .06, .05)); bl = mat('blue', (.05, .15, .7)); ye = mat('yellow', (.95, .7, .05)); gn = mat('green', (.08, .5, .15)); mt = mat('play_mat', (.3, .55, .35)); fl = mat('floorboards', (.5, .33, .2)); blk = mat('black', (.03, .03, .03)); wh = mat('white', (.9, .9, .9))
put('floor', box('floor', 40, 34, .2), R, (0, 0, -.2), m=fl); put('playmat', box('playmat', 24, 20, .06), R, (0, 0, 0), m=mt)
def brick(n, x, y, z, studs):
    return merge(n, box('b', x, y, z), *[cyl('s', .12, .08, 10, off=(px, py, z)) for px, py in studs])
tb = brick('tower_brick', 1.6, 1.6, .8, [(a, b) for a in (-.4, .4) for b in (-.4, .4)]); wb = brick('wall_brick', 2.4, .8, .8, [(-.8, 0), (0, 0), (.8, 0)])
z0 = .06; n = 0
for name, x, y, h in (('FL', -4, -2, 4), ('FR', 4, -2, 4), ('BL', -4, 5, 6), ('BR', 4, 5, 6)):
    for i in range(h): put(f'tw_{name}_{i + 1}', tb, C, (x, y, z0 + i * .8), m=gr)
    put(f'tw_{name}_roof', cyl('cone', 1.05, 1.5, 24, r2=.03), C, (x, y, z0 + h * .8), m=rd); put(f'tw_{name}_pole', cyl('pole', .04, .9, 8), C, (x, y, z0 + h * .8 + 1.45), m=wh); put(f'tw_{name}_flag', box('flag', .6, .03, .35, off=(.32, 0, .7)), C, (x, y, z0 + h * .8 + 1.45), m=ye if name[0] == 'F' else bl)
for x0, y0, rz, k in ((-1.95, 5, 0, 3), (-4, .1, 90, 2), (4, .1, 90, 2)):
    for lv in range(2):
        for i in range(k):
            d = i * (1.95 if rz == 0 else 2.45); put('wall_brick' + (f'.{n:03}' if n else ''), wb, C, (x0 + (0 if rz else d), y0 + (d if rz else 0) , z0 + lv * .8), (0, 0, rad(rz)), m=gr, sc=(.8 if rz == 0 else 1, 1, 1)); n += 1
put('gate_arch', merge('gate_arch', box('a', .8, .8, 1.6, off=(-1.4, 0, .8)), box('b', .8, .8, 1.6, off=(1.4, 0, .8)), box('c', 3.6, .8, .8, off=(0, 0, 2))), C, (0, -2, z0), m=rd)
def car(n, loc, m):
    e = empty(n, T, loc); put(n + '_body', box('cb', .9, 1.9, .4), T, (0, 0, .18), m=m, parent=e); put(n + '_cabin', box('cc', .75, .9, .35), T, (0, .1, .58), m=wh, parent=e)
    for i, (x, y) in enumerate([(-.45, -.6), (.45, -.6), (-.45, .6), (.45, .6)]): put(f'{n}_wh{i}', cyl('w', .22, .16, 14, base=False, rot=(0, rad(90), 0)), T, (x, y, .22), m=blk, parent=e)
car('car_red', (-7.5, -5, z0), rd); car('car_blue', (2, -6.5, z0), bl); car('car_green', (8, -3, z0), gn)
put('loose_brick', wb.copy(), T, (-2.5, -6, z0), (0, 0, rad(35))); D = bpy.data.objects; D['loose_brick'].data.materials.clear(); D['loose_brick'].data.materials.append(ye)
for i in range(4): put(f'marble.{i:03}', ball('marble', .2), T, (6 + i * .6, -7 - (i % 2) * .5, z0 + .2), m=(bl, gn, rd, ye)[i])
def fig(n, loc, m):
    e = put(n, cyl('body', .32, .9, 14, r2=.2), T, loc, m=m); put(n + '_head', ball('hd', .27), T, (0, 0, 1.1), m=ye, parent=e)
for i, (x, y) in enumerate([(-1, 1), (0, 1.6), (1.2, .8), (0, -4)]): fig(f'knight_{i}', (x, y, z0), (bl, rd, gn, wh)[i])
lamp('window', R, (-10, -12, 20), 5000, 'AREA'); cam(R, (14, -26, 18), (0, 0, 1.5), 35)
finish()
