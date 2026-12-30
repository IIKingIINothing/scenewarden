import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start()
W = coll('Facade'); N = coll('Windows'); I = coll('Interior'); S = coll('Street'); H = coll('Construction'); L = coll('Lights')
brk = mat('Brick', (.42, .16, .1), .9); pls = mat('Plaster', (.82, .8, .74), .8); frm = mat('Window frame', (.9, .9, .88), .4); gl = mat('Glazing', (.3, .45, .5), .05); st = mat('Limestone', (.7, .66, .56), .7)
asp = mat('Asphalt', (.06, .06, .065), .9); pav = mat('Pavement', (.45, .44, .42), .9); met = mat('Black iron', (.03, .03, .03), .5, 1); grn = mat('Leaves', (.08, .22, .05), 1); wd = mat('Oak', (.4, .24, .11), .5)
WX, WH = 14, 10.2
brick = put('StreetWall_Brick', box('StreetWall', WX, .24, WH), W, (0, 0, 0), m=brk); plas = put('StreetWall_Lining', box('Lining', WX - .5, .08, WH), W, (0, .20, 0), m=pls)
put('SideWall_W', box('SideWall', .24, 8, WH), W, (-6.88, 4.12, 0), m=brk); put('SideWall_E', box('SideWall', .24, 8, WH), W, (6.88, 4.12, 0), m=brk)
for f in range(4): put(f'FloorSlab_{f}', box('FloorSlab', 13.4, 7.8, .2), I, (0, 4.2, 3.3 * f + .0), m=pls)
put('Cornice', box('Cornice', 14.6, .6, .35), W, (0, -.1, WH), m=st); put('Plinth', box('Plinth', 14.2, .1, .5), W, (0, -.17, 0), m=st)
# opening cutters
def cutter(name, me, x, z, n, rows):
    o = put(name, me, H, (x, 0, z)); o.display_type = 'WIRE'; o.hide_render = True
    a = o.modifiers.new('Array', 'ARRAY'); a.count = n; a.use_relative_offset = False; a.use_constant_offset = True; a.constant_offset_displace = rows
    for w in (brick, plas):
        b = w.modifiers.new('Boolean', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = o; b.solver = 'EXACT'
    return o
up = (0, 0, 3.3)
cutter('Cube.033', box('Cube.033', 1.1, 1.4, 1.7), -5.0, .95, 3, up); cutter('Cube.034', box('Cube.034', 1.1, 1.4, 1.7), 2.6, .95, 3, up); cutter('Cube.035', box('Cube.035', 1.1, 1.4, 1.7), 5.0, .95, 3, up)
cutter('Cylinder.014', cyl('Cylinder.014', .5, 1.4, 32, base=False, rot=(rad(90), 0, 0)), -.6, 1.9, 3, up)
sf, sg = merge('SashFrame', box('a', 1.1, .1, .07), box('b', 1.1, .1, .07, (0, 0, 1.665)), box('c', .07, .1, 1.7, (-.515, 0, .85)), box('d', .07, .1, 1.7, (.515, 0, .85)), box('e', .05, .08, 1.7)), box('SashGlass', 1.0, .02, 1.6, (0, 0, .85))
for c, x in enumerate((-5.0, 2.6, 5.0)):
    for f in range(3):
        o = put(f'Sash_{f}{"ACD"[c]}', sf, N, (x, 0, .95 + 3.3 * f), m=frm); put(f'SashGlass_{f}{"ACD"[c]}', sg, N, m=gl, parent=o)
        put(f'Sill_{f}{"ACD"[c]}', box('Sill', 1.3, .2, .08), N, (0, -.18, -.08), m=st, parent=o)
        cr = put(f'CurtainRail_{f}{"ACD"[c]}', cyl('CurtainRail', .015, 1.4, 8, base=False, rot=(0, rad(90), 0)), I, (0, .35, 1.8), m=met, parent=o)
        for k in (-1, 1): put(f'Curtain_{f}{"ACD"[c]}{"LR"[k>0]}', box('Curtain', .25, .05, 1.8, (0, 0, -.9)), I, (.55 * k, 0, 0), m=pls, parent=cr)
rf, rg, rt = ring('RoundFrame', .47, .05, 40, 8, rot=(rad(90), 0, 0)), cyl('RoundGlass', .46, .02, 40, base=False, rot=(rad(90), 0, 0)), ring('RoundTrim', .55, .035, 40, 6, rot=(rad(90), 0, 0))
for f in range(3):
    o = put(f'RoundWindow_{f}', rf, N, (-.6, 0, 1.9 + 3.3 * f), m=frm); put(f'RoundGlass_{f}', rg, N, m=gl, parent=o); put(f'RoundTrim_{f}', rt, N, (0, .25, 0), m=wd, parent=o); put(f'RoundHood_{f}', rt, N, (0, -.13, 0), m=st, parent=o, sc=(1.08, 1, 1.08), objmat=True)
put('Pavement', box('Pavement', 26, 3, .15, (0, 0, -.075)), S, (0, -1.7, 0), m=pav); put('Roadway', box('Roadway', 26, 7, .1, (0, 0, -.15)), S, (0, -6.7, 0), m=asp)
for i in range(9): put(f'KerbStone_{i+1}', box('Kerb', 2.7, .2, .25, (0, 0, -.1)), S, (-11 + 2.75 * i, -3.2, 0), m=st)
for i in range(4):
    p = put(f'StreetLamp_{i+1}', cyl('LampPost', .06, 4, 12), S, (-9 + 6 * i, -2.9, 0), m=met); put(f'StreetLampHead_{i+1}', ball('LampHead', .2, 12), S, (0, 0, 4.1), m=frm, parent=p)
for i in range(5):
    p = put(f'Planter_{i+1}', box('Planter', .9, .4, .45), S, (-4.6 + 2.6 * i, -.6, 0), m=wd); put(f'Shrub_{i+1}', ball('Shrub', .35, 10, sc=(1.2, .6, .8)), S, (0, 0, .6), m=grn, parent=p)
lamp('Sun', L, (-6, -12, 14), 3, 'SUN', rot=(rad(50), rad(-20), 0)); cam(L, (-3, -17, 5), (0, 0, 4.6), 32); finish()
