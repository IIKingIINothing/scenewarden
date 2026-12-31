"""Scene-building helpers shared by the build.py files."""
import bpy, bmesh, math, sys, random
from mathutils import Vector, Matrix, Euler
rad = math.radians

def start(scale=1.0, unit='METERS', f0=1, f1=120, world=(.05, .05, .06)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.unit_settings.system = 'METRIC'; s.unit_settings.scale_length = scale; s.unit_settings.length_unit = unit
    s.frame_start, s.frame_end = f0, f1
    w = bpy.data.worlds.new('World'); s.world = w; w.color = world
    random.seed(7)
    return s

def coll(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    return c

def mat(name, rgb, rough=.5, metal=0., emit=0.):
    m = bpy.data.materials.new(name)
    if not m.node_tree: m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*rgb, 1); m.diffuse_color = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    return m

def _done(bm, name, off=(0, 0, 0), rot=None):
    if rot: bmesh.ops.transform(bm, matrix=Euler(rot).to_matrix().to_4x4(), verts=bm.verts)
    bmesh.ops.translate(bm, vec=off, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me

def box(name, x, y, z, off=None, base=True, rot=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(x, y, z), verts=bm.verts)
    return _done(bm, name, off or ((0, 0, z / 2) if base else (0, 0, 0)), rot)

def cyl(name, r, h, seg=16, r2=None, off=None, base=True, rot=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    return _done(bm, name, off or ((0, 0, h / 2) if base else (0, 0, 0)), rot)

def ball(name, r, seg=16, off=(0, 0, 0), sc=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    bmesh.ops.scale(bm, vec=sc, verts=bm.verts)
    return _done(bm, name, off)

def ring(name, R, r, seg=32, s2=8, rot=None, off=(0, 0, 0)):
    v = []; f = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(s2):
            b = 2 * math.pi * j / s2
            v.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
            f.append((i * s2 + j, ((i + 1) % seg) * s2 + j, ((i + 1) % seg) * s2 + (j + 1) % s2, i * s2 + (j + 1) % s2))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f)
    if rot: me.transform(Euler(rot).to_matrix().to_4x4())
    me.transform(Matrix.Translation(off)); return me

def merge(name, *mes):
    bm = bmesh.new()
    for m in mes: bm.from_mesh(m)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mes: bpy.data.meshes.remove(m)
    return me

def put(name, data, c, loc=(0, 0, 0), rot=(0, 0, 0), m=None, parent=None, sc=(1, 1, 1), objmat=False):
    o = bpy.data.objects.new(name, data); c.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = sc
    if parent: o.parent = parent
    if m:
        if objmat:
            if not data.materials: data.materials.append(None)
            o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
        elif not data.materials: data.materials.append(m)
    return o

def empty(name, c, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, size=.3, kind='PLAIN_AXES'):
    o = put(name, None, c, loc, rot, parent=parent); o.empty_display_size = size; o.empty_display_type = kind
    return o

def lamp(name, c, loc, energy=200, kind='POINT', rgb=(1, .95, .85), rot=(0, 0, 0), parent=None):
    l = bpy.data.lights.new(name, kind); l.energy = energy; l.color = rgb
    return put(name, l, c, loc, rot, parent=parent)

def cam(c, loc, look, lens=35):
    d = bpy.data.cameras.new('Camera'); d.lens = lens
    o = put('Camera', d, c, loc, (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler())
    bpy.context.scene.camera = o; return o

def text(name, body, c, loc, size=.3, rot=(rad(90), 0, 0), m=None, parent=None):
    d = bpy.data.curves.new(name, 'FONT'); d.body = body; d.size = size; d.align_x = 'CENTER'; d.extrude = size * .04
    return put(name, d, c, loc, rot, m, parent)

def curve(name, pts, cyclic=False, bevel=0., kind='POLY'):
    d = bpy.data.curves.new(name, 'CURVE'); d.dimensions = '3D'; d.bevel_depth = bevel; d.bevel_resolution = 2
    s = d.splines.new(kind); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyclic; return d

def curves_of(ob):
    ad = ob.animation_data
    return ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves

def key(ob, path, vals, idx=-1, interp=None, name=None):
    """vals: {frame: value}"""
    for f, v in vals.items():
        if path.startswith('['): ob[path[2:-2]] = v
        elif idx >= 0:
            getattr(ob, path)[idx] = v
        else: setattr(ob, path, v)
        ob.keyframe_insert(path, index=idx, frame=f)
    if name: ob.animation_data.action.name = name
    if interp:
        for fc in curves_of(ob):
            for k in fc.keyframe_points: k.interpolation = interp

def drive(ob, path, expr, idx=-1, **vars):
    """vars: name=(obj,'prop path') or (obj,'LOC_X',space) or ('DIFF',a,b)"""
    d = ob.driver_add(path, idx) if idx >= 0 else ob.driver_add(path)
    d.driver.type = 'SCRIPTED'
    for n, v in vars.items():
        q = d.driver.variables.new(); q.name = n
        if v[0] == 'DIFF':
            q.type = 'LOC_DIFF'; q.targets[0].id = v[1]; q.targets[1].id = v[2]
        elif len(v) == 3:
            q.type = 'TRANSFORMS'; t = q.targets[0]; t.id = v[0]; t.transform_type = v[1]; t.transform_space = v[2]
        else:
            q.type = 'SINGLE_PROP'; q.targets[0].id = v[0]; q.targets[0].data_path = v[1]
    d.driver.expression = expr
    return d

def finish():
    s = bpy.context.scene; s.frame_set(s.frame_start)
    out = sys.argv[sys.argv.index('--') + 1]
    n = len(bpy.data.objects)
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=False)
    print('BUILT', n, 'objects')

def hall(c, w, d, h, fl=(.35, .35, .34), wl=(.6, .6, .57), names=('Floor', 'wall_N', 'wall_W')):
    """floor with its top at z=0, back wall at +Y, side wall at -X"""
    F, W = mat('floor_paint', fl, .8), mat('wall_paint', wl, .9)
    put(names[0], box(names[0], w, d, .2, (0, 0, -.1)), c, m=F)
    put(names[1], box(names[1], w, .2, h, (0, 0, h / 2)), c, (0, d / 2 + .1, 0), m=W)
    put(names[2], box(names[2], .2, d, h, (0, 0, h / 2)), c, (-w / 2 - .1, 0, 0), m=W)

def many(name, data, c, locs, m=None, rots=None, first=0):
    """the messy way real files repeat things: name, name.001, name.002 on one mesh"""
    out = []
    for i, l in enumerate(locs):
        n = i + first
        out.append(put(name + (f'.{n:03}' if n else ''), data, c, l, (0, 0, rots[i] if rots else 0), m))
    return out

def drum(name, r=.29, h=.88):
    return merge(name, cyl('a', r, h, 20), *[ring('b', r, .012, 20, 6, off=(0, 0, z)) for z in (.02, h / 3, 2 * h / 3, h - .02)])
def pallet(name):
    return merge(name, *[box('a', 1.2, .14, .022, (0, y, .12)) for y in (-.43, -.215, 0, .215, .43)],
                 *[box('b', .1, 1, .108, (x, 0, .054)) for x in (-.5, 0, .5)])
def tube(name, r, wall, h, seg=48):
    """open pipe wall, closed solid"""
    v, f = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg; c, s = math.cos(a), math.sin(a)
        for R, z in ((r, 0), (r, h), (r - wall, h), (r - wall, 0)): v.append((R * c, R * s, z))
        j = (i + 1) % seg
        for k in range(4): f.append((i * 4 + k, j * 4 + k, j * 4 + (k + 1) % 4, i * 4 + (k + 1) % 4))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.validate(); return me
def nla(ob, action, start, name):
    """put an action on its own NLA track"""
    ad = ob.animation_data; tr = ad.nla_tracks.new(); tr.name = name
    st = tr.strips.new(name, start, action); st.action_slot = action.slots[0]; return st
