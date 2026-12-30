import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=120)
Q = coll('Quarry'); D1 = coll('Digger 1'); D2 = coll('Digger 2'); TR = coll('Dump truck'); L = coll('Lights'); P = coll('Site props')
yel = mat('Paint yellow', (.8, .45, .02), .4); org = mat('Paint orange', (.75, .16, .02), .4); blk = mat('Track black', (.03, .03, .03), .8); gls = mat('Glass', (.1, .2, .25), .05); stl = mat('Worn steel', (.35, .34, .33), .4, 1)
dirt = mat('Dirt', (.25, .16, .09), 1); rock = mat('Rock', (.32, .3, .28), .9); cone = mat('Cone orange', (.9, .2, .02)); wht = mat('Truck white', (.8, .8, .8), .3)
put('PitFloor', box('PitFloor', 40, 40, .5, (0, 0, -.25)), Q, m=dirt)
for i in range(5): put(f'Bench_{i+1}', box('Bench', 40 - 2 * i, 2, 1.5), Q, (0, 13 + 1.6 * i, 1.2 * i), m=rock)
for i in range(45):
    r = random.uniform(.15, .7); put(f'Boulder_{i+1:02}', ball('Boulder', r, 8, sc=(1, random.uniform(.6, 1), random.uniform(.5, .9))), Q, (random.uniform(-17, 17), random.uniform(7.5, 11.5), r * .3), (0, 0, random.uniform(0, 6)), rock)
SLEW, BOOM, STICK, TIP = (0, 0, 1.0), (0, .9, 1.7), (0, 5.0, 4.2), (0, 7.2, 2.3)
arm = bpy.data.armatures.new('Digger'); rigs = []
r1 = empty('x', D1); bpy.data.objects.remove(r1)
def mk(name, c):
    o = bpy.data.objects.new(name, arm); c.objects.link(o); rigs.append(o); return o
r1 = mk('Rig_Digger_1', D1)
bpy.context.view_layer.objects.active = r1; bpy.ops.object.mode_set(mode='EDIT')
def bone(n, h, t, p=None, con=False):
    b = arm.edit_bones.new(n); b.head = h; b.tail = t; b.parent = arm.edit_bones[p] if p else None; b.use_connect = con; return b
bone('house', SLEW, (0, 0, 2)); bone('boom', BOOM, STICK, 'house'); bone('stick', STICK, TIP, 'boom', True); bone('bucket', TIP, (0, 6.9, 1.3), 'stick', True)
bpy.ops.object.mode_set(mode='OBJECT')
r1.location = (0, 0, 0); r2 = mk('Rig_Digger_2', D2); r2.location = (-12, -4, 0); r2.rotation_euler.z = rad(50)
def beam(name, a, b, w, h0, h1):
    a, b = Vector(a), Vector(b); d = b - a; L_ = d.length
    me = bpy.data.meshes.new(name)
    v = [(-w / 2, 0, -h0), (w / 2, 0, -h0), (w / 2, 0, h0), (-w / 2, 0, h0), (-w / 2, L_, -h1), (w / 2, L_, -h1), (w / 2, L_, h1), (-w / 2, L_, h1)]
    me.from_pydata(v, [], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); return me
def frame_of(a, b):
    y = (Vector(b) - Vector(a)).normalized(); x = Vector((1, 0, 0)); z = x.cross(y)
    return Matrix.Translation(a) @ Matrix((x, y, z)).transposed().to_4x4()
bm_, sm_ = beam('Boom', BOOM, STICK, .5, .3, .22), beam('Stick', STICK, TIP, .36, .22, .13)
bkt = merge('Bucket', box('a', 1.1, .08, 1.0, (0, .1, .5)), box('b', 1.1, .8, .08, (0, .45, 1.0)), box('c', .06, .8, .95, (-.54, .45, .55)), box('d', .06, .8, .95, (.54, .45, .55)))
house = box('House', 2.4, 3, 1.3, (0, -.5, .65)); cab = box('Cab', .9, 1.3, 1.0); tooth = cyl('Tooth', .05, .22, 6, .01)
def bp(o, rig, bn, M):
    o.parent = rig; o.parent_type = 'BONE'; o.parent_bone = bn
    B = rig.data.bones[bn]; o.matrix_basis = Matrix(); o.matrix_parent_inverse = (B.matrix_local @ Matrix.Translation((0, B.length, 0))).inverted(); o.matrix_basis = M
for n, (rig, C, pt) in enumerate(((r1, D1, yel), (r2, D2, org)), 1):
    def a(name, me, bn, M, m): o = put(f'{name}_{n}', me, C, m=m, objmat=True); bp(o, rig, bn, M); return o
    T = Matrix.Translation
    for k in (-1, 1): put(f'Crawler_{"LR"[k>0]}_{n}', box('Crawler', .55, 3.8, .85), C, (1.1 * k, 0, 0), m=blk, parent=rig)
    put(f'Undercarriage_{n}', cyl('Undercarriage', .7, .3, 24), C, (0, 0, .72), m=stl, parent=rig)
    a('House', house, 'house', T((0, 0, 1.0)), pt); a('Cab', cab, 'house', T((-.75, .4, 2.3)), gls); a('Exhaust', cyl('Exhaust', .06, .6), 'house', T((.8, -1.2, 2.3)), blk)
    a('Boom', bm_, 'boom', frame_of(BOOM, STICK), pt); a('Stick', sm_, 'stick', frame_of(STICK, TIP), pt)
    b = a('Bucket', bkt, 'bucket', T((0, TIP[1] - .75, TIP[2] - 1.05)), stl)
    for i in range(5): put(f'Tooth_{n}{i+1}', tooth, C, (-.45 + .225 * i, .1, 0), (rad(180), 0, 0), m=stl, parent=b)
    a('BoomLamp', ball('BoomLamp', .12), 'boom', T((.4, 2.6, 3.4)), wht)
bpy.context.view_layer.update()
def pose(rig, bn, ang, frame=None, ax=0):
    p = rig.pose.bones[bn]; p.rotation_mode = 'XYZ'; p.rotation_euler[ax] = rad(ang)
    if frame: p.keyframe_insert('rotation_euler', index=ax, frame=frame)
for bn, ks in dict(boom={1: 0, 30: -22, 60: -10, 90: 8, 120: 0}, stick={1: 0, 30: 18, 60: -30, 90: -10, 120: 0}, bucket={1: 0, 30: 15, 60: -45, 90: -50, 120: 0}).items():
    for f, v in ks.items(): pose(r1, bn, v, f)
for f, v in {1: 0, 60: 0, 90: 75, 120: 0}.items(): pose(r1, 'house', v, f, 1)
r1.animation_data.action.name = 'DigCycle'
pose(r2, 'boom', -14); pose(r2, 'stick', -28); pose(r2, 'bucket', -40)
tk = empty('Truck', TR, (-7.0, 1.5, 0), (0, 0, rad(95)), size=1)
put('TruckChassis', box('Chassis', 1.4, 6, .3, (0, 0, .85)), TR, m=blk, parent=tk); put('TruckCab', box('TruckCab', 2.2, 1.6, 1.9), TR, (0, 2.3, 1), m=wht, parent=tk)
bed = put('TruckBed', box('Bed', 2.3, 4, .9), TR, (0, -.8, 1.05), m=stl, parent=tk)
put('TruckLoad', ball('Load', 1, 12, sc=(1, 1.8, .4)), TR, (0, 0, .9), m=dirt, parent=bed)
for i in range(6): put(f'TruckWheel_{i+1}', cyl('Wheel', .5, .35, 20, base=False, rot=(0, rad(90), 0)), TR, (1.0 * (-1) ** i, (2.2, -.9, -2.1)[i // 2], .5), m=blk, parent=tk)
for i in range(16): put(f'TrafficCone_{i+1:02}', cyl('TrafficCone', .2, .6, 12, .03), P, (-15 + 2 * i, -10, 0), m=cone)
for i in range(12):
    p = put(f'FencePost_{i+1:02}', box('FencePost', .1, .1, 1.4), P, (-16.5 + 3 * i, -13, 0), m=stl)
    put(f'FenceRail_{i+1:02}', box('FenceRail', 3, .04, .1, (1.5, 0, 1.2)), P, m=stl, parent=p)
lamp('Sun', L, (5, -5, 20), 3, 'SUN', rot=(rad(35), rad(15), 0)); cam(L, (16, -12, 7), (-1, 3, 1.5)); finish()
