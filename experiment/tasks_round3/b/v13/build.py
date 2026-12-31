import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); R = coll('Room'); F = coll('Furniture'); E = coll('Equipment'); X = coll('misc')
wall = mat('paint_wall', (.78, .82, .8)); lino = mat('lino', (.35, .42, .45)); st = mat('chrome', (.7, .7, .72), .2, 1); wh = mat('white_plastic', (.9, .9, .9))
vin = mat('vinyl_teal', (.05, .3, .33)); blk = mat('rubber', (.03, .03, .03)); wood = mat('beech', (.6, .42, .25)); cur = mat('curtain_fabric', (.75, .55, .5)); red = mat('red', (.7, .05, .05)); gl = mat('glass', (.6, .75, .85), .05); pap = mat('paper', (.95, .95, .92))
put('Floor', box('Floor', 8, 7, .1), R, (0, 0, -.1), m=lino)
put('wall_back', box('wall_back', 8, .15, 1), R, (0, 3.57, 0), m=wall); put('wall_back_top', box('wbt', 8, .15, .6), R, (0, 3.57, 2.4), m=wall)
put('window_glass', box('wg', 7.8, .03, 1.4), R, (0, 3.57, 1), m=gl)
for i in range(5): put(f'window_mullion.{i:03}', box('mullion', .08, .1, 1.4), R, (-3.9 + i * 1.95, 3.57, 1), m=wh)
put('wall_left', box('wall_left', .15, 7, 3), R, (-4.07, 0, 0), m=wall)
put('table_base', box('tb', .6, 1.4, .45), F, (-1.6, 0, 0), m=wh); put('table_pad', box('tp', .75, 1.95, .14), F, (-1.6, 0, .45), m=vin); put('table_pillow', box('tpl', .5, .3, .09), F, (-1.6, .75, .59), m=pap); put('table_paper_roll', cyl('tpr', .06, .7, off=(0, 0, 0), rot=(0, rad(90), 0)), F, (-1.6, 1.05, .52), m=pap)
# trolley: everything hangs from the frame
t = put('trolley', merge('trolley', *[box('l', .03, .03, .85, off=(x, y, .5)) for x in (-.3, .3) for y in (-.2, .2)]), E, (.4, -1.5, 0), m=st)
for i, z in enumerate((.25, .9)): put(f'trolley_tray.{i:03}', box('tray', .66, .46, .03), E, (0, 0, z), m=st, parent=t)
for i, (x, y) in enumerate([(-.3, -.2), (.3, -.2), (-.3, .2), (.3, .2)]): put(f'castor.{i:03}', ball('castor', .04), E, (x, y, .04), m=blk, parent=t)
put('kidney_dish', cyl('kd', .09, .04, r2=.11), E, (-.18, .05, .93), m=st, parent=t); put('jar_swabs', cyl('js', .045, .13), E, (.2, .1, .93), m=gl, parent=t); put('jar_lid', cyl('jl', .048, .02), E, (.2, .1, 1.06), m=st, parent=t)
put('box_gloves', box('bg', .22, .12, .08), E, (.05, -.12, .93), m=vin, parent=t); put('bandage_01', cyl('bn', .035, .07), E, (-.1, 0, .28), m=pap, parent=t); put('bandage_02', cyl('bn', .035, .07), E, (.05, .08, .28), m=pap, parent=t)
# wheelchair
w = empty('wheelchair', E, (2.4, .4, 0), (0, 0, rad(-30)))
put('wc_seat', box('ws', .46, .45, .05), E, (0, 0, .48), m=blk, parent=w); put('wc_back', box('wb', .46, .04, .45), E, (0, .22, .53), m=blk, parent=w)
for sx, n in ((-1, 'L'), (1, 'R')):
    put('wc_wheel_' + n, ring('ww', .3, .02, rot=(0, rad(90), 0)), E, (sx * .28, .08, .32), m=blk, parent=w); put('wc_front_' + n, cyl('wf', .07, .03, base=False, rot=(0, rad(90), 0)), E, (sx * .2, -.35, .07), m=blk, parent=w)
    put('wc_arm_' + n, box('wa', .05, .35, .04), E, (sx * .26, 0, .7), m=wh, parent=w); put('wc_foot_' + n, box('wft', .14, .16, .02), E, (sx * .1, -.42, .14), m=st, parent=w)
put('curtain_rail', cyl('cr', .015, 2.6, rot=(rad(90), 0, 0), off=(0, 1.3, 0)), F, (-.7, 1.4, 2.3), m=st)
def drape(n):
    v = []; f = []; k = 60
    for i in range(k + 1):
        for z in (.35, 2.28): v.append((.05 * math.sin(i * .9), 1.2 * i / k, z))
    for i in range(k): f.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); return me
put('curtain_a', drape('curtain_a'), F, (-.7, -1.1, 0), m=cur); put('curtain_b', drape('curtain_b'), F, (-.7, .15, 0), m=cur)
for i in range(3): put(f'chair_visitor.{i:03}', merge('cv', box('a', .45, .45, .05, off=(0, 0, .45)), box('b', .45, .04, .5, off=(0, -.22, .7)), *[box('l', .03, .03, .45, off=(x, y, .22)) for x in (-.2, .2) for y in (-.2, .2)]), F, (1 + i * .6, -3, 0), m=wood)
put('sink', box('sink', .6, .45, .2), F, (-3.7, 2, .8), m=wh); put('tap', cyl('tap', .015, .25), F, (-3.9, 2, 1), m=st); put('bin_clinical', cyl('bin', .17, .5), F, (-3.7, 1.3, 0), m=red)
for i in range(4): put(f'poster_{i}', box('po', .01, .5, .7), X, (-3.98, -3 + i * .8, 1.3), m=pap)
put('scales', box('sc', .35, .4, .06), E, (3.3, 2.6, 0), m=wh); put('scales_post', cyl('sp', .02, 1.1), E, (3.3, 2.78, .06), m=st)
put('gym_ball', ball('gb', .35, 24), X, (3.3, -1.6, .35), m=red); put('gym_ball.001', ball('gb', .27, 24), X, (3.4, -.9, .27), m=vin)
for i in range(3): put(f'dumbbell.{i:03}', merge('db', ball('a', .05, off=(-.1, 0, 0)), ball('b', .05, off=(.1, 0, 0)), box('c', .2, .02, .02, base=False)), X, (3.2, -2.3 - i * .2, .05), m=blk)
lamp('ceiling_1', R, (-1.5, 0, 2.9), 150); lamp('ceiling_2', R, (2, 0, 2.9), 150); cam(R, (3.8, -6.5, 3.2), (-.3, .5, .7), 28)
finish()
