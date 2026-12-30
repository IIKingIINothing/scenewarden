import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(.001, 'MILLIMETERS')
S = coll('Scenery'); T = coll('Track'); X = coll('Crossing'); B = coll('Buildings'); R = coll('Rolling stock'); L = coll('Lights')
brd = mat('Plywood', (.45, .3, .16)); grs = mat('Static grass', (.1, .22, .05), 1); wht = mat('White paint', (.85, .85, .82)); rail = mat('Nickel silver', (.6, .57, .5), .3, 1); slp = mat('Sleeper brown', (.12, .07, .04), .9)
brk = mat('Brick', (.4, .13, .08), .9); roof = mat('Slate', (.12, .13, .16)); brs = mat('Brass', (.7, .5, .15), .3, 1); lens = mat('Lantern red', (.9, .05, .03), emit=2); rd = mat('Tarmac', (.07, .07, .075), .9); grn = mat('Loco green', (.02, .2, .07), .3); trk = mat('Bark', (.15, .09, .05)); cnp = mat('Foliage', (.08, .25, .05), 1)
put('Baseboard', box('Baseboard', 1800, 900, 30, (0, 0, -15)), S, m=brd); put('GrassMat', box('GrassMat', 1790, 890, 2, (0, 0, 1)), S, m=grs)
def oval(rx, ry, st, n, z):
    return [(rx * math.cos(a) + (st if math.cos(a) > 1e-9 else -st), ry * math.sin(a), z) for a in (2 * math.pi * (i + .5) / n for i in range(n))]
for k, d in enumerate((-8.25, 8.25)):
    c = curve(f'Rail_{k+1}', oval(330 + d, 330 + d, 420, 72, 7), True, 1.2); put(f'Rail_{k+1}', c, T, m=rail)
# sleepers: straight part as single objects
for i in range(56): put(f'Sleeper_{i+1:03}', box('Sleeper', 4.5, 32, 3), T, (-412 + 15 * i, -330, 2), m=slp)
put('Road', box('Road', 70, 460, 3, (0, 0, 1.5)), X, (180, -300, 2), m=rd)
def post(): return merge('GatePost', box('a', 6, 6, 28), cyl('b', 4.6, 3, 4, .3, off=(0, 0, 29.5), rot=(0, 0, 0)))
pl = put('GatePost_1', post(), X, (138, -375, 2), m=wht)
pr = put('Cube.007', post(), X, (222, -375, 2), m=wht)
for nm, p in (('LampBody_1', pl), ('LampBody_2', pr)):
    o = put(nm, cyl(nm, 3, 7, 12), X, m=brs)
    top = max(p.data.vertices, key=lambda v: v.co.z).index
    o.parent = p; o.parent_type = 'VERTEX'; o.parent_vertices[0] = top
    put(nm.replace('Body', 'Lens'), ball('Lens', 2.6, 12, (0, 0, 9)), X, m=lens, parent=o)
for k, x in ((1, 150), (2, 210)):
    put(f'BarrierPivot_{k}', box('Pivot', 7, 5, 20), X, (x, -372, 2), m=slp)
    put(f'BarrierArm_{k}', box('Arm', 30, 2, 3, (15 * (-1) ** (k + 1), 0, 0)), X, (x, -372, 23), m=wht)
# fence: posts are placed along a line by geometry nodes
def fence_tree(name, use_input):
    g = bpy.data.node_groups.new(name, 'GeometryNodeTree'); N = g.nodes; K = g.links
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    sp = g.interface.new_socket('Spacing', in_out='INPUT', socket_type='NodeSocketFloat'); sp.default_value = 30
    if use_input: g.interface.new_socket('Upright', in_out='INPUT', socket_type='NodeSocketObject')
    i = N.new('NodeGroupInput'); o = N.new('NodeGroupOutput')
    mc = N.new('GeometryNodeMeshToCurve'); rs = N.new('GeometryNodeResampleCurve')
    try: rs.inputs['Mode'].default_value = 'Length'
    except Exception: rs.mode = 'LENGTH'
    ip = N.new('GeometryNodeInstanceOnPoints'); oi = N.new('GeometryNodeObjectInfo'); oi.inputs['As Instance'].default_value = True
    if use_input: K.new(i.outputs['Upright'], oi.inputs['Object'])
    else: oi.inputs['Object'].default_value = pr
    vm = N.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; vm.inputs['Scale'].default_value = .6
    j = N.new('GeometryNodeJoinGeometry'); pr_ = N.new('GeometryNodeCurveToMesh'); cc = N.new('GeometryNodeCurvePrimitiveCircle'); cc.inputs['Radius'].default_value = .8; cc.inputs['Resolution'].default_value = 6
    tr = N.new('GeometryNodeSetPosition'); tr.inputs['Offset'].default_value = (0, 0, 12); sm = N.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = wht
    K.new(i.outputs[0], mc.inputs[0]); K.new(mc.outputs[0], rs.inputs['Curve']); K.new(i.outputs['Spacing'], rs.inputs['Length'])
    K.new(rs.outputs[0], ip.inputs['Points']); K.new(oi.outputs['Geometry'], ip.inputs['Instance']); K.new(oi.outputs['Scale'], vm.inputs[0]); K.new(vm.outputs[0], ip.inputs['Scale'])
    K.new(mc.outputs[0], pr_.inputs[0]); K.new(cc.outputs[0], pr_.inputs[1]); K.new(pr_.outputs[0], tr.inputs[0]); K.new(tr.outputs[0], sm.inputs[0]); K.new(sm.outputs[0], j.inputs[0]); K.new(ip.outputs[0], j.inputs[0]); K.new(j.outputs[0], o.inputs[0])
    for n, x in zip(N, range(99)): n.location = (x * 180, 0)
    return g, sp
def line(name, pts, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name); me.from_pydata(pts, [(a, a + 1) for a in range(len(pts) - 1)], []); return put(name, me, S, loc)
g1, _ = fence_tree('Lineside', False); g2, sp = fence_tree('Paling', True)
f1 = line('LinesideFence', [(-700, -418, 2), (100, -418, 2)]); f1.modifiers.new('Lineside', 'NODES').node_group = g1
f2 = line('PaddockFence', [(-300, 60, 2), (250, 60, 2), (250, -120, 2), (-300, -120, 2), (-300, 60, 2)])
md = f2.modifiers.new('Paling', 'NODES'); md.node_group = g2
for it in g2.interface.items_tree:
    if it.in_out == 'INPUT' and it.name == 'Upright': getattr(md.properties.inputs, it.identifier).value = pr
    if it.in_out == 'INPUT' and it.name == 'Spacing': getattr(md.properties.inputs, it.identifier).value = 40.0
def house(n, x, y, w, d, h, rz=0):
    b = put(n, box(n, w, d, h), B, (x, y, 2), (0, 0, rz), brk)
    put(n + '_Roof', cyl('Roof', max(w, d) * .75, h * .5, 4, 4, rot=(0, 0, rad(45)), off=(0, 0, h * .25)), B, (0, 0, h), m=roof, parent=b, sc=(w / max(w, d), d / max(w, d), 1))
    put(n + '_Door', box('Door', 14, 1.5, 28), B, (w * .2, -d / 2, 0), m=wht, parent=b)
    for i in (-1, 0): put(f'{n}_Window{i+2}', box('Window', 12, 1.5, 14), B, (i * w * .28, -d / 2, h * .5), m=roof, parent=b)
    return b
house('SignalBox', 300, -400, 60, 40, 62); house('Station', -260, -265, 210, 55, 50); house('GoodsShed', -480, 60, 120, 80, 65, .2); house('Cottage_1', 480, 80, 70, 50, 45, -.3); house('Cottage_2', 600, -60, 70, 50, 45, .4)
put('Platform', box('Platform', 380, 45, 12), B, (-260, -285, 2), m=rd)
for i in range(3):
    c = put(f'Coach_{i+1}', box('Coach', 130, 32, 34), R, (-330 + 140 * i, -330, 14), m=grn if i == 2 else brk)
    for k in range(4): put(f'CoachWheel_{i+1}{k+1}', cyl('CoachWheel', 6, 3, 14, base=False, rot=(rad(90), 0, 0)), R, ((-45, 45)[k // 2], 8.25 * (-1) ** k, -5), m=rail, parent=c)
for i in range(34):
    while True:
        x, y = random.uniform(-820, 820), random.uniform(180, 400)
        if not (abs(math.hypot(max(abs(x) - 420, 0), y) - 330) < 45): break
    h = random.uniform(40, 80); t = put(f'Tree_{i+1:02}', cyl('Trunk', 3, h * .5, 6), S, (x, y, 2), m=trk)
    put(f'TreeTop_{i+1:02}', ball('Foliage', h * .3, 10), S, (0, 0, h * .6), m=cnp, parent=t)
lamp('Key', L, (400, -900, 1200), 5e6); lamp('Fill', L, (-700, -500, 900), 2e6); cam(L, (300, -1100, 520), (120, -250, 0)); bpy.data.cameras[0].clip_end = 10000; finish()
