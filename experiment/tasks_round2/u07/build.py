import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=240)
G = coll('Field'); BL = coll('Balloons'); V_ = coll('Vehicles'); T = coll('Stalls'); L = coll('Lights')
grs = mat('Meadow', (.1, .24, .05), 1); wck = mat('Wicker', (.38, .22, .09), .9); rope = mat('Rope', (.55, .47, .32), .9); stl = mat('Steel', (.5, .5, .52), .3, 1); wht = mat('White canvas', (.88, .87, .83), .8)
red, blu, yel, grn = mat('Ripstop red', (.75, .03, .03)), mat('Ripstop blue', (.03, .1, .55)), mat('Ripstop yellow', (.85, .6, .03)), mat('Ripstop green', (.03, .35, .1)); blk = mat('Tyre', (.02, .02, .02), .9); pal = mat('Ripstop cream', (.85, .8, .65))
put('Field', box('Field', 60, 50, .3, (0, 0, -.15)), G, m=grs)
gen = empty('InflationFan', G, (0, -14, .5)); gen['pressure'] = .25; key(gen, '["pressure"]', {1: .25, 80: 1.}, name='FanSchedule')
put('FanHousing', cyl('FanHousing', .7, .5, 24, base=False, rot=(rad(90), 0, 0)), G, m=stl, parent=gen)
H = 12.
prof = [(0, 1.0), (.08, 1.7), (.18, 2.7), (.3, 3.7), (.45, 4.5), (.6, 4.8), (.75, 4.3), (.87, 3.1), (.96, 1.4), (1, 0)]
def envelope(name):
    n = 24; me = bpy.data.meshes.new(name); v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z * H) for z, r in prof[:-1] for i in range(n)] + [(0, 0, H)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 2) for i in range(n)]
    t = (len(prof) - 2) * n; f += [(t + i, t + (i + 1) % n, len(v) - 1) for i in range(n)]
    me.from_pydata(v, [], f)
    for p in me.polygons: p.material_index = (p.index % n) // 3 % 2
    return me
env = {}
def balloon(tag, me, x, y, m1, m2, rise):
    d = empty(f'Drift_{tag}', BL, (x, y, 3.2), size=1); key(d, 'location', {90: 3.2, 230: 3.2 + rise}, 2, name=f'Lift_{tag}')
    fresh = not me.materials
    if fresh: me.materials.append(None); me.materials.append(None)
    e = put(f'Envelope_{tag}', me, BL, parent=d)
    for i, m in enumerate((m1, m2)): e.material_slots[i].link = 'OBJECT'; e.material_slots[i].material = m
    if not me.shape_keys:
        e.shape_key_add(name='Basis'); k = e.shape_key_add(name='Full')
        for i, q in enumerate(e.data.shape_keys.key_blocks['Basis'].points):
            c = Vector(q.co); u = c.z / H; w_ = .45 + .55 * max(0, 1 - u * 6)
            q.co = (c.x * w_, c.y * w_, c.z * .62); me.vertices[i].co = q.co
        for i, q in enumerate(k.points): pass
        # Full holds the round shape
        n = 24
        for j, (z, r) in enumerate(prof[:-1]):
            for i in range(n): k.points[j * n + i].co = (r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z * H)
        k.points[len(k.points) - 1].co = (0, 0, H)
        drive(me.shape_keys, 'key_blocks["Full"].value', 'p', p=(gen, '["pressure"]'))
    key(e, 'scale', {1: 1., 60: 1.03, 120: 1., 180: 1.03, 240: 1.}, 2, name=f'Breathing_{tag}')
    b = put(f'Basket_{tag}', merge('Basket', box('a', 1.4, 1.4, .1), *[box('s', 1.4 if i < 2 else .08, .08 if i < 2 else 1.4, 1.0, ((0, 0, .7, -.7)[i], (.7, -.7, 0, 0)[i], .55)) for i in range(4)]), BL, (0, 0, -3.1), m=wck, parent=e)
    put(f'Burner_{tag}', cyl('Burner', .18, .5, 12), BL, (0, 0, 2.2), m=stl, parent=b)
    for i in range(4): put(f'Rope_{tag}{i+1}', cyl('Rope', .025, 2.05, 6), BL, (.68 * (-1) ** i, .68 * (-1) ** (i // 2), 1.05), m=rope, parent=b)
    for i in range(2): put(f'GasBottle_{tag}{i+1}', cyl('GasBottle', .16, .8, 12), BL, (.4 * (-1) ** i, .35, .1), m=stl, parent=b)
    put(f'MouthRing_{tag}', ring('MouthRing', 1.02, .05, 24, 6), BL, m=rope, parent=e)
    fl = put(f'Pennant_{tag}', merge('Pennant', cyl('a', .03, 1.1, 6), box('b', .9, .02, .5, (.45, 0, .8))), BL, m=m2)
    fl.parent = e; fl.parent_type = 'VERTEX'; fl.parent_vertices[0] = len(me.vertices) - 1
    return e
shared = envelope('Envelope')
balloon('Red', shared, -8, 2, red, pal, 9); balloon('Blue', shared, 6, 6, blu, pal, 7); balloon('Green', envelope('Envelope.001'), 18, -2, grn, yel, 5); balloon('Yellow', envelope('Envelope.002'), -21, 8, yel, grn, 6)
for i in range(6):
    v = put(f'Car_{i+1}', merge('Car', box('a', 1.7, 4, .7, (0, 0, .65)), box('b', 1.5, 2, .55, (0, -.2, 1.25))), V_, (-22 + 3 * i, -19, 0), m=(red, blu, wht, grn, stl, yel)[i])
    for k in range(4): put(f'CarWheel_{i+1}{k+1}', cyl('CarWheel', .33, .2, 16, base=False, rot=(0, rad(90), 0)), V_, (.8 * (-1) ** k, 1.25 * (-1) ** (k // 2), .33), m=blk, parent=v)
for i in range(6):
    t = put(f'Tent_{i+1}', box('TentBody', 3, 3, 2), T, (3 + 4 * i, -18, 0), m=wht); put(f'TentRoof_{i+1}', cyl('TentRoof', 2.3, 1.2, 4, .02, rot=(0, 0, rad(45)), off=(0, 0, .6)), T, (0, 0, 2), m=(red, blu, yel)[i % 3], parent=t); put(f'TentCounter_{i+1}', box('TentCounter', 2.4, .4, 1), T, (0, 1.75, 0), m=wck, parent=t)
for i in range(20): put(f'RopeStake_{i+1:02}', cyl('RopeStake', .05, 1, 8), G, (-28 + 2.95 * i, -9.5, 0), m=wck)
lamp('Sun', L, (-15, -20, 25), 3, 'SUN', rot=(rad(45), rad(-20), 0)); cam(L, (0, -48, 9), (0, 0, 9), 30); finish()
