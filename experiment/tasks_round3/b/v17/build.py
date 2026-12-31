import sys; sys.path.insert(0, '/srv/blind3b')
from blib import *
s = start(); R = coll('Ward room 12'); B = coll('Bed'); E = coll('Equipment'); X = coll('visitor bits')
wall = mat('wall_cream', (.85, .82, .74)); fl = mat('vinyl_floor', (.4, .5, .5)); wh = mat('bed_white', (.9, .9, .92)); st = mat('bed_steel', (.6, .62, .65), .3, 1); mt = mat('mattress_blue', (.15, .3, .5)); ln = mat('linen', (.93, .93, .9)); blk = mat('rubber', (.03, .03, .03)); gy = mat('handset_grey', (.35, .37, .4)); rd = mat('call_red', (.85, .04, .04)); ye = mat('tulip', (.95, .7, .1)); gn = mat('green', (.1, .4, .12)); wood = mat('wood', (.55, .38, .22)); gl = mat('glass', (.7, .85, .9), .05)
put('Floor', box('Floor', 6, 6, .1), R, (0, 0, -.1), m=fl); put('wall_head', box('wh', 6, .12, 2.8), R, (0, 1.9, 0), m=wall); put('wall_side', box('ws', .12, 6, 2.8), R, (-3.06, 0, 0), m=wall)
ctl = empty('BED_CONTROL', B, (0, -1.7, 0), size=.4, kind='CIRCLE')
for n, mx in (('height_cm', 40.), ('backrest_deg', 75.), ('knee_deg', 40.)):
    ctl[n] = 0.; ctl.id_properties_ui(n).update(min=0., max=mx)
ad = bpy.data.armatures.new('bed_rig'); rig = put('bed_rig', ad, B); bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT'); eb = ad.edit_bones
def bone(n, h, t, p=None):
    b = eb.new(n); b.head, b.tail = h, t; b.roll = 0
    if p: b.parent = eb[p]
bone('lift', (0, 0, .25), (0, 0, .5)); bone('backrest', (0, .1, .55), (0, 1, .55), 'lift'); bone('knee', (0, -.1, .55), (0, -1, .55), 'lift')
bpy.ops.object.mode_set(mode='OBJECT')
for pb in rig.pose.bones: pb.rotation_mode = 'XYZ'
sg = {n: (1 if rig.data.bones[n].matrix_local.to_3x3().col[0].x > 0 else -1) for n in ('backrest', 'knee')}
drive(rig, 'pose.bones["lift"].location', 'h * 0.01', 1, h=(ctl, '["height_cm"]'))
drive(rig, 'pose.bones["backrest"].rotation_euler', f'a * {sg["backrest"] * .0174533}', 0, a=(ctl, '["backrest_deg"]')); drive(rig, 'pose.bones["knee"].rotation_euler', f'a * {-sg["knee"] * .0174533}', 0, a=(ctl, '["knee_deg"]'))
bpy.context.view_layer.update()
def on(b, name, data, loc, m=None, rot=(0, 0, 0)):
    o = put(name, data, B, m=m); o.parent = rig; o.parent_type = 'BONE'; o.parent_bone = b; bpy.context.view_layer.update()
    o.matrix_world = Matrix.LocRotScale(Vector(loc), Euler(rot), None); return o
put('bed_base', box('bb', .7, 1.6, .1), B, (0, 0, .14), m=st)
for i, (x, y) in enumerate([(-.38, -.85), (.38, -.85), (-.38, .85), (.38, .85)]): put(f'bed_castor.{i:03}', cyl('bc', .07, .05, base=False, rot=(0, rad(90), 0)), B, (x, y, .07), m=blk); put(f'bed_leg.{i:03}', box('bl', .05, .1, .1), B, (x * .9, y, .1), m=st)
on('lift', 'bed_frame', box('bf', .9, 2.1, .06), (0, 0, .44), st); on('lift', 'bed_column', box('bc', .3, .5, .2), (0, 0, .25), wh); on('lift', 'headboard', box('hb', .95, .04, .55), (0, 1.12, .5), wh); on('lift', 'footboard', box('fb', .95, .04, .4), (0, -1.12, .5), wh)
on('lift', 'mattress_seat', box('ms', .88, .2, .12), (0, 0, .55), mt); on('backrest', 'mattress_back', box('mb', .88, .9, .12, off=(0, .45, .06)), (0, .1, .55), mt); on('knee', 'mattress_leg', box('ml', .88, .9, .12, off=(0, -.45, .06)), (0, -.1, .55), mt)
on('backrest', 'pillow', ball('pillow', .3, 16, sc=(1.1, .65, .25)), (0, .72, .74), ln); on('knee', 'blanket', box('bk', .9, .7, .03), (0, -.6, .67), ln)
for sx, n in ((-1, 'A'), (1, 'B')):
    on('backrest', 'siderail_' + n, merge('sr', *[box('h', .025, .75, .035, off=(0, 0, z)) for z in (.12, .26, .4)], *[box('v', .025, .04, .45, off=(0, y, .2)) for y in (-.36, 0, .36)]), (sx * .475, .58, .55), wh)
hs = merge('handset', box('a', .03, .08, .17), cyl('b', .02, .012, 12, base=False, rot=(0, rad(90), 0), off=(.018, 0, .115)), cyl('c', .006, .12, 8, off=(0, 0, .225)))
hs.materials.append(gy); hs.materials.append(rd)
for p in hs.polygons:
    if 6 <= p.index < 20: p.material_index = 1
on('backrest', 'nurse_call_handset', hs, (.505, .4, .75))
for k, v in (('height_cm', 12.), ('backrest_deg', 32.), ('knee_deg', 10.)): ctl[k] = v
# surroundings
put('drip_stand', merge('ds', cyl('a', .015, 1.9, 8), box('b', .4, .04, .04), box('c', .04, .4, .04), box('d', .3, .02, .02, off=(0, 0, 1.88))), E, (1.2, 1.1, 0), m=st); put('drip_bag', box('db', .12, .03, .22), E, (1.33, 1.1, 1.62), m=gl)
put('locker', box('lk', .45, .45, .75), E, (-1.2, 1.4, 0), m=wood); put('water_jug', cyl('wj', .06, .2, r2=.07), E, (-1.3, 1.4, .75), m=gl); put('vase', cyl('va', .04, .16, r2=.06), X, (-1.08, 1.45, .75), m=wh)
for i in range(5): put(f'tulip.{i:03}', merge('tl', cyl('a', .004, .28, 5), ball('b', .025, 8, off=(0, 0, .29))), X, (-1.08 + .02 * math.cos(i * 1.3), 1.45 + .02 * math.sin(i * 1.3), .85), (rad(8) * math.cos(i), rad(8) * math.sin(i), 0), m=ye)
put('monitor', box('mo', .4, .08, .3), E, (.9, 1.78, 1.5), m=blk); put('monitor_bracket', box('mob', .06, .1, .06), E, (.9, 1.82, 1.4), m=st)
for i in range(3): put(f'gas_outlet_{i}', cyl('go', .04, .04, 14, base=False, rot=(rad(90), 0, 0)), R, (-.4 + i * .2, 1.83, 1.5), m=(wh, gn, blk)[i])
put('overbed_table', merge('ot', box('a', .8, .4, .03, off=(0, 0, .95)), box('b', .05, .05, .95, off=(.37, 0, .47)), box('c', .7, .05, .05, off=(0, 0, .05))), E, (1.6, -.9, 0), m=wood)
for i in range(2): put(f'visitor_chair.{i:03}', merge('vc', box('a', .5, .5, .06, off=(0, 0, .45)), box('b', .5, .05, .5, off=(0, .24, .75)), *[box('l', .03, .03, .45, off=(x, y, .22)) for x in (-.22, .22) for y in (-.22, .22)]), X, (-2, -.6 - i * .9, 0), (0, 0, rad(90)), m=gn)
for i in range(4): put(f'get_well_card.{i:03}', box('gc', .12, .01, .17), X, (-1.8 - i * .18, 1.83, 1.4), m=(ye, rd, mt, ln)[i])
put('bin', cyl('bin', .15, .4), E, (2.4, 1.4, 0), m=st)
lamp('ceiling', R, (0, 0, 2.7), 120); cam(R, (3.2, -3.6, 2.2), (0, .2, .7), 32)
finish()
