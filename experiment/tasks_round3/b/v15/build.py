import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); B = coll('Borders'); L = coll('plant_library'); G = coll('Garden'); X = coll('terrace stuff')
gra = mat('grass', (.12, .32, .07)); soil = mat('soil', (.1, .06, .04)); bri = mat('brick_wall', (.5, .22, .15)); sto = mat('york_stone', (.6, .55, .48)); lf = mat('leaf_green', (.1, .3, .08)); pur = mat('allium_purple', (.45, .1, .55)); lav = mat('lavender_flower', (.45, .4, .8)); blu = mat('catmint_blue', (.2, .3, .75)); red = mat('salvia_red', (.7, .05, .12)); str_ = mat('stipa_straw', (.75, .65, .35)); ter = mat('terracotta', (.6, .25, .13)); oak = mat('oak', (.45, .33, .2)); st = mat('steel', (.5, .5, .52), .4, 1)
def plant(n, stems, h, r, tip, ml, mt):
    ps = []; ts = []
    for i in range(stems):
        a = i * 2.4; x, y = r * math.cos(a) * (i / stems), r * math.sin(a) * (i / stems)
        ps.append(cyl('s', .008, h, 5, off=(x, y, h / 2))); ts.append(tip(x, y, h))
    a = merge('stems', *ps); na = len(a.polygons); me = merge(n, a, *ts); me.materials.append(ml); me.materials.append(mt)
    for p in me.polygons:
        if p.index >= na: p.material_index = 1
    return me
lib = [plant('allium', 3, .6, .15, lambda x, y, h: ball('t', .06, 8, off=(x, y, h)), lf, pur), plant('catmint', 6, .25, .2, lambda x, y, h: cyl('t', .03, .1, 6, r2=.01, off=(x, y, h)), lf, blu),
       plant('lavender', 9, .32, .16, lambda x, y, h: cyl('t', .014, .12, 5, off=(x, y, h)), lf, lav), plant('salvia', 5, .4, .14, lambda x, y, h: cyl('t', .02, .2, 6, r2=.005, off=(x, y, h)), lf, red),
       plant('stipa', 8, .45, .22, lambda x, y, h: box('t', .02, .02, .16, off=(x, y, h)), str_, str_)]
for i, m in enumerate(lib): put(m.name, m, L, (20 + i, 0, 0))
ng = bpy.data.node_groups.new('border_planting', 'GeometryNodeTree')
ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
N = ng.nodes.new; K = ng.links.new
gi, go, ip, ci = N('NodeGroupInput'), N('NodeGroupOutput'), N('GeometryNodeInstanceOnPoints'), N('GeometryNodeCollectionInfo')
ci.inputs['Collection'].default_value = L; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True; ip.inputs['Pick Instance'].default_value = True
def attr(n, t):
    a = N('GeometryNodeInputNamedAttribute'); a.data_type = t; a.inputs['Name'].default_value = n; return next(o for o in a.outputs if o.enabled and o.name == 'Attribute')
cx = N('ShaderNodeCombineXYZ'); er = N('FunctionNodeEulerToRotation')
K(gi.outputs[0], ip.inputs['Points']); K(ci.outputs[0], ip.inputs['Instance']); K(attr('plant_id', 'INT'), ip.inputs['Instance Index']); K(attr('size', 'FLOAT'), ip.inputs['Scale']); K(attr('turn', 'FLOAT'), cx.inputs['Z']); K(cx.outputs[0], er.inputs[0]); K(er.outputs[0], ip.inputs['Rotation']); K(ip.outputs[0], go.inputs[0])
for i, n in enumerate((gi, ci, ip, go)): n.location = (i * 220 - 400, 0)
for bn, x0, y0, w, h in (('border_left', -4.2, 0, 1.2, 8), ('border_right', 4.2, 0, 1.2, 8), ('border_back', 0, 5, 6, 1.1)):
    put(bn + '_soil', box('soil', w + .2, h + .2, .1), B, (x0, y0, -.03), m=soil)
    pts = []; nx, ny = max(2, round(w / .5)), max(2, round(h / .5))
    for i in range(nx):
        for j in range(ny): pts.append((-w / 2 + (i + .5) * w / nx + random.uniform(-.08, .08), -h / 2 + (j + .5) * h / ny + random.uniform(-.08, .08), 0))
    me = bpy.data.meshes.new(bn); me.from_pydata(pts, [], [])
    a = me.attributes.new('plant_id', 'INT', 'POINT'); b = me.attributes.new('size', 'FLOAT', 'POINT'); c = me.attributes.new('turn', 'FLOAT', 'POINT')
    for i in range(len(pts)): a.data[i].value = (i * 3 + i // 4) % 5; b.data[i].value = random.uniform(.85, 1.2); c.data[i].value = random.uniform(0, 6.28)
    o = put(bn + '_plants', me, B, (x0, y0, .07)); m = o.modifiers.new('planting', 'NODES'); m.node_group = ng
bpy.context.view_layer.layer_collection.children['plant_library'].exclude = True
put('lawn', box('lawn', 14, 14, .1), G, (0, 0, -.1), m=gra); put('path', box('path', 1.2, 8, .03), G, (0, 0, 0), m=sto)
for n, x, y, w, d in (('wall_N', 0, 6.6, 13, .3), ('wall_W', -6.4, 0, .3, 13), ('wall_E', 6.4, 0, .3, 13)): put(n, box(n, w, d, 1.8), G, (x, y, 0), m=bri); put(n + '_coping', box('cop', w + .1, d + .1, .08), G, (x, y, 1.8), m=sto)
put('terrace', box('terrace', 8, 2.4, .06), G, (0, -5.6, 0), m=sto)
for i, x in enumerate((-3, -1.4, 1.4, 3)):
    put(f'pot_{i}', cyl('pot', .17, .35, 18, r2=.24), X, (x, -5, .06), m=ter)
put('pot_0_lavender', lib[2], X, (-3, -5, .38), sc=(1.2,) * 3); put('pot_3_lavender', lib[2], X, (3, -5, .38), (0, 0, 1), sc=(1.2,) * 3)
for i, x in ((1, -1.4), (2, 1.4)): put(f'pot_{i}_box_ball', ball('bb', .27, 14), X, (x, -5, .55), m=lf)
for i in range(6): put(f'step_stone.{i:03}', cyl('ss', .22, .04, 10), G, (-1.6 - i * .32, 2.5 - .1 * i, 0), m=sto)
put('bench', merge('bn', box('a', 1.5, .4, .05, off=(0, 0, .45)), box('b', .06, .4, .43, off=(-.65, 0, .22)), box('c', .06, .4, .43, off=(.65, 0, .22))), X, (0, -6.2, .06), m=oak)
put('sundial', merge('sd', cyl('a', .15, .9, 12, r2=.1), cyl('b', .22, .04, 20, off=(0, 0, .92))), G, (2, 1, 0), m=sto); put('gnomon', box('gn', .01, .2, .12), G, (2, 1, .94), m=st)
for i in range(8): put(f'edging.{i:03}', box('ed', .06, 1, .1), B, (-3.45, -3.6 + i * 1.02, 0), m=bri); put(f'edging.{i + 8:03}', box('ed', .06, 1, .1), B, (3.45, -3.6 + i * 1.02, 0), m=bri)
lamp('Sun', G, (5, -5, 10), 3, 'SUN', rot=(rad(45), rad(20), 0)); cam(G, (0, -13, 7), (0, 0, 0), 32)
finish()
