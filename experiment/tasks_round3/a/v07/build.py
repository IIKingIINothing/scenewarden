import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from blib import *
s = start(f1=80); r = coll('Lab 3.14'); bn = coll('bench'); rk = coll('racks'); it = coll('instruments')
hall(r, 7, 5, 3, (.45, .47, .5), (.75, .77, .78))
wh, epx, glass, cap, teal, bk, gr = mat('laminate', (.8, .8, .8), .4), mat('epoxy top', (.05, .05, .06), .3), mat('vial glass', (.55, .7, .72), .05), mat('cap red', (.7, .03, .03)), mat('rack PP', (.02, .35, .38)), mat('abs black', (.02, .02, .02)), mat('instrument grey', (.6, .62, .64))
put('bench_top', box('bt', 5, .8, .04), bn, (0, 1.9, .88), m=epx); many('bench_unit', box('bu', .9, .7, .86), bn, [(x, 1.9, 0) for x in (-2, -.95, .95, 2)], wh); many('stool', merge('stl', cyl('a', .18, .05, 20, off=(0, 0, .6)), cyl('b', .03, .6)), bn, [(-.8, .8, 0), (.9, .9, 0)], bk)
v = merge('vial_15ml', cyl('a', .012, .1, 16), cyl('b', .0135, .018, 16, off=(0, 0, .107)))
v.materials.append(glass); v.materials.append(cap)
for p in v.polygons: p.material_index = int(p.center.z > .0975)
vial = put('vial.012', v, bn, (.62, 1.72, .9335), (0, rad(90), rad(25)))
ng = bpy.data.node_groups.new('fill_rack', 'GeometryNodeTree'); ng.is_modifier = True
ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); so = ng.interface.new_socket('Object', in_out='INPUT', socket_type='NodeSocketObject'); ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
N = ng.nodes; a = N.new('NodeGroupInput'); z = N.new('NodeGroupOutput'); oi = N.new('GeometryNodeObjectInfo'); ip = N.new('GeometryNodeInstanceOnPoints'); oi.inputs['As Instance'].default_value = True
for p, q in ((a.outputs[0], ip.inputs['Points']), (a.outputs[1], oi.inputs['Object']), (oi.outputs['Geometry'], ip.inputs['Instance']), (ip.outputs[0], z.inputs[0])): ng.links.new(p, q)
rack = merge('rack', box('a', .3, .13, .006, (0, 0, .01)), box('b', .3, .13, .005, (0, 0, .06)), box('c', .006, .13, .07, (-.15, 0, .035)), box('d', .006, .13, .07, (.15, 0, .035)))
for i, (x, miss) in enumerate(((-1.5, (3, 9)), (-1.0, (0, 1, 2)), (1.4, (11,)))):
    t = 'ABC'[i]; put(f'rack_{t}', rack, rk, (x, 1.95, .92), m=teal)
    me = bpy.data.meshes.new(f'pts_{t}'); me.from_pydata([(-.12 + .048 * (k % 6), -.035 + .07 * (k // 6), .013) for k in range(12) if k not in miss], [], [])
    o = put(f'samples_{t}', me, rk, (x, 1.95, .92)); md = o.modifiers.new('GeometryNodes', 'NODES'); md.node_group = ng
    try: md[so.identifier] = vial
    except Exception: getattr(md.properties.inputs, so.identifier).value = vial
put('balance', merge('bal', box('a', .22, .3, .08), cyl('b', .06, .02, 24, off=(0, 0, .09))), it, (.3, 1.9, .92), m=gr); put('balance_display', box('bd', .1, .005, .03), it, (.3, 1.747, .945), m=bk)
put('centrifuge', merge('cf', box('a', .5, .5, .28), cyl('b', .2, .05, 28, off=(0, 0, .3))), it, (2.05, 1.95, .92), m=gr); put('microscope', merge('mic', box('a', .18, .24, .04), box('b', .05, .06, .36, (0, .08, .2)), cyl('c', .03, .16, 14, off=(0, -.02, .3))), it, (-2.1, 1.9, .92), m=wh)
bt = merge('duran', cyl('a', .045, .13, 20), cyl('b', .02, .05, 16, off=(0, 0, .155))); many('bottle', bt, it, [(-.5 + .12 * i, 2.1, .92) for i in range(5)], glass)
put('shelf', box('shelf', 4, .28, .03), bn, (0, 2.34, 1.6), m=wh); many('bottle_amber', bt, it, [(-1.6 + .3 * i, 2.34, 1.63) for i in range(9)], cap)
put('eyewash', cyl('ew', .08, .1), r, (-3.3, -1, 1), m=teal); put('door', box('door', .06, .95, 2.05), r, (-3.48, -.2, 0), m=wh); text('Text', 'LAB 3.14', r, (0, 2.48, 2.4), .2, m=bk)
put('waste_bin', cyl('bin', .16, .45, 20), bn, (.35, 2.1, 0), m=bk); put('fire_ext', cyl('fe', .08, .5, 16), r, (3.2, 2.2, .1), m=cap); put('notebook', box('nb', .2, .28, .015), bn, (0, 1.75, .92), rot=(0, 0, .2), m=teal)
lamp('panel L', r, (-1.5, 0, 2.9), 80, 'AREA'); lamp('panel R', r, (1.5, 0, 2.9), 80, 'AREA'); cam(r, (.8, -2, 2), (0, 1.9, 1)); finish()
