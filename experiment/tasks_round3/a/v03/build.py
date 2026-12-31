import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=100); b = coll('Theatre'); fly = coll('Flys'); lx = coll('LX'); rg = coll('rig_helpers'); se = coll('Set')
bk, wood, steel, rope, red, gel, wh = mat('blacks', (.015, .015, .018), 1), mat('stage ply', (.12, .08, .05), .7), mat('alu pipe', (.6, .6, .62), .3, 1), mat('hemp', (.45, .36, .22), 1), mat('house tabs', (.4, .02, .03), .9), mat('par black', (.03, .03, .03), .4), mat('canvas flat', (.7, .66, .55), .9)
hall(b, 14, 10, 9.5, (.1, .07, .05), (.05, .05, .055), ('stage_floor', 'back wall', 'wall_SR'))
put('proscenium', merge('pros', box('a', 2, .4, 7, (-6, 0, 3.5)), box('b', 2, .4, 7, (6, 0, 3.5)), box('c', 14, .4, 1.5, (0, 0, 7.75))), b, (0, -4.6, 0), m=wh)
many('grid_beam', box('gb', 12, .15, .2), b, [(0, y, 9) for y in (-3, -1.5, 0, 1.5, 3)], steel)
can = merge('par64', cyl('a', .11, .32, 14, base=False), ring('b', .115, .012, 14, 6, off=(0, 0, -.16))); yoke = box('yoke', .28, .03, .2); pul = cyl('sheave', .09, .05, 16, base=False, rot=(rad(90), 0, 0))
n = 0; e = 0
for i, (y, z) in enumerate(((-3, 6.4), (-1.5, 6), (0, 6.2), (1.5, 5.6), (3, 6.5))):
    bt = put(f'batten_{i+1}', cyl('pipe48', .03, 9, 12, base=False, rot=(0, rad(90), 0)), fly, (0, y, z), m=steel)
    for x in (-4, 0, 4):
        h = 8.9 - z; r = put('rope' + (f'.{e:03}' if e else ''), cyl('rope', .015, h, 8), fly, (x, y, z), m=rope)
        r.data.name = f'rope_{e}'; g = r.vertex_groups.new(name='Group'); g.add([q.index for q in r.data.vertices if q.co.z < .01], 1, 'REPLACE')
        em = empty(f'Empty.{e:03}', rg, (x, y, z), size=.15); bpy.context.view_layer.update()
        k = r.modifiers.new('Hook', 'HOOK'); k.object = em; k.vertex_group = 'Group'; k.matrix_inverse = em.matrix_world.inverted() @ r.matrix_world
        put('sheave' + (f'.{e:03}' if e else ''), pul, fly, (x, y, 8.9), m=steel); e += 1
    if i in (1, 2, 3):
        for x in (-3, -1.6, 1.6, 3):
            yk = put('yoke' + (f'.{n:03}' if n else ''), yoke, lx, (x, 0, -.24), parent=bt, m=steel)
            put('par_can' + (f'.{n:03}' if n else ''), can, lx, (0, 0, -.1), (rad(25), 0, 0), parent=yk, m=gel); n += 1
many('tabs', box('tabs', 1.6, .06, 6.1), fly, [(-3.7, -3, .2), (3.7, -3, .2)], red); put('cyc', box('cyc', 9, .03, 6.2), fly, (0, 3, .2), m=wh)
many('flat', box('flat', 1.2, .06, 3), se, [(-3.5, 2.2, 0), (-2.2, 2.3, 0), (2.4, 2.2, 0), (3.6, 2.1, 0)], wh); many('rostrum', box('ros', 2, 1, .4), se, [(-1, 1, 0), (1, 1, 0)], wood)
lamp('Key', b, (3, -8, 7), 900, 'AREA'); lamp('worklight', b, (0, 1, 8.2), 400); cam(b, (0, -14, 4), (0, 0, 4)); finish()
