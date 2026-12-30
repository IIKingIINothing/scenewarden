import bpy
from mathutils import Vector
D=bpy.data;S=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
r=lambda v:tuple(round(x,4) for x in v)
def props(x,skip=()):
    o=[]
    for p in x.bl_rna.properties:
        i=p.identifier
        if i in('rna_type','name','type') or i in skip or p.is_readonly and p.type!='POINTER' and p.type!='COLLECTION':continue
        try:v=getattr(x,i)
        except Exception:continue
        if p.type=='COLLECTION':continue
        if hasattr(v,'name'):v='<%s>'%v.name
        elif hasattr(v,'__len__') and not isinstance(v,str):v=str([round(a,4) if isinstance(a,float) else a for a in v]) if len(v)<17 else '..'
        d=getattr(p,'default',None)
        if v==d or v is None or v=='' :continue
        o.append(f'{i}={v}')
    return ' '.join(o)
def anim(id,tag):
    a=getattr(id,'animation_data',None)
    if not a:return
    if a.action:
        print(f'  ANIM {tag} action={a.action.name} users={a.action.users} slot={a.action_slot.identifier if a.action_slot else None}')
        for l in a.action.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for f in cb.fcurves: print('    ',cb.slot.identifier,f.data_path,f.array_index,'mute' if f.mute else '',[(round(k.co.x,2),round(k.co.y,4),k.interpolation) for k in f.keyframe_points][:14],[(m.type,props(m)) for m in f.modifiers])
    for t in a.nla_tracks: print('   NLA',t.name,t.mute,[(s.name,s.action.name if s.action else None,s.frame_start,s.frame_end,s.blend_type) for s in t.strips])
    for f in a.drivers:
        d=f.driver; print('   DRIVER',tag,f.data_path,f.array_index,d.type,d.expression,[(v.name,v.type,[(t.id.name if t.id else None,t.data_path,t.bone_target,t.transform_type,t.transform_space) for t in v.targets]) for v in d.variables],[(m.type,props(m)) for m in f.modifiers],[tuple(k.co) for k in f.keyframe_points])
print('SCENES',[s.name for s in D.scenes],'frame',S.frame_current,S.frame_start,S.frame_end,'unit',S.unit_settings.system,S.unit_settings.scale_length,S.unit_settings.length_unit,'cam',S.camera, 'cursor',r(S.cursor.location))
anim(S,'scene')
print('scene props',{k:S[k] for k in S.keys()})
for t in D.texts: print('TEXT',t.name,repr(t.as_string()[:1500]))
def lc(l,n=0):
    c=l.collection;print(' '*n,'COL',c.name,'excl',l.exclude,'hv',l.hide_viewport,'c.hv',c.hide_viewport,'hr',c.hide_render,'off',r(c.instance_offset),[o.name for o in c.objects] if len(c.objects)<60 else len(c.objects))
    for k in l.children:lc(k,n+2)
lc(S.view_layers[0].layer_collection)
for c in D.collections:
    if c.name not in [x.name for x in S.collection.children_recursive]:print('UNLINKED COL',c.name,r(c.instance_offset),[o.name for o in c.objects],[k.name for k in c.children])
print('MATS');
for m in D.materials:
    print(' ',m.name,'u',m.users,'dc',r(m.diffuse_color),m.use_nodes)
    anim(m,m.name)
    if m.node_tree:
        anim(m.node_tree,m.name)
        for n in m.node_tree.nodes:
            i=n.inputs.get('Base Color'); print('    ',n.type,n.name,r(i.default_value) if i else '',i.is_linked if i else '', n.node_tree.name if n.type=='GROUP' and n.node_tree else '')
        L=m.node_tree.links
        if len(L)>1: print('    ',[(l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in L])
print('NG')
for g in D.node_groups:
    print(' ',g.name,g.type,g.users);anim(g,g.name)
    for n in g.nodes: print('    ',n.type,n.name,getattr(n,'operation',''),[(i.name,r(i.default_value) if hasattr(i.default_value,'__len__') and not isinstance(i.default_value,str) else i.default_value) for i in n.inputs if hasattr(i,'default_value') and not i.is_linked])
    print('    ',[(l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in g.links])
print('OBJ')
for o in D.objects:
    e=o.evaluated_get(dg);mw=e.matrix_world
    print('*',o.name,o.type,'data',o.data.name if o.data else None,o.data.users if o.data else '','par',(o.parent.name,o.parent_type,o.parent_bone) if o.parent else None,'L',r(o.location),'R',o.rotation_mode,r(o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler),'S',r(o.scale),'W',r(mw.translation), 'dim',r(e.dimensions),end=' ')
    if o.data and o.type in('MESH','CURVE','FONT','SURFACE'):
        me=e.to_mesh()
        if me and len(me.vertices):
            vs=[mw@v.co for v in me.vertices]
            print('BB',r([min(v[i] for v in vs) for i in range(3)]),r([max(v[i] for v in vs) for i in range(3)]),'nv',len(vs),end=' ')
            if o.type=='MESH':print('raw',len(o.data.vertices),end=' ')
        e.to_mesh_clear()
    print()
    ex=[]
    if o.parent and o.matrix_parent_inverse!=o.matrix_parent_inverse.Identity(4):ex.append('PINV T%s S%s R%s'%tuple(r(x) for x in (o.matrix_parent_inverse.translation,o.matrix_parent_inverse.to_scale(),o.matrix_parent_inverse.to_euler())))
    if o.delta_location.length or tuple(o.delta_scale)!=(1,1,1) or any(o.delta_rotation_euler):ex.append(f'DELTA {r(o.delta_location)} {r(o.delta_rotation_euler)} {r(o.delta_scale)}')
    if any(o.lock_location) or any(o.lock_scale) or any(o.lock_rotation):ex.append(f'LOCK {o.lock_location[:]}{o.lock_rotation[:]}{o.lock_scale[:]}')
    if o.hide_viewport or o.hide_render or o.hide_get():ex.append(f'HIDE v{o.hide_viewport} r{o.hide_render} g{o.hide_get()}')
    if o.instance_type!='NONE':ex.append(f'INST {o.instance_type} {o.instance_collection.name if o.instance_collection else None}')
    if o.keys():ex.append('PROPS %s'%{k:(o[k] if not hasattr(o[k],'to_dict') else '..') for k in o.keys()})
    if o.material_slots:ex.append('MAT %s'%[(s.material.name if s.material else None,s.link) for s in o.material_slots])
    if o.type=='MESH':
        ex.append('VG %s'%[g.name for g in o.vertex_groups]) if o.vertex_groups else 0
        sk=o.data.shape_keys
        if sk:ex.append('SK %s'%[(k.name,k.value,k.mute,k.relative_key.name) for k in sk.key_blocks])
        if len(o.material_slots)>1:
            c={}
            for p in o.data.polygons:c[p.material_index]=c.get(p.material_index,0)+1
            ex.append(f'MI {c}')
    if o.type=='CURVE':
        ex.append('CURVE bevel %s taper %s fill %s'%(o.data.bevel_depth,o.data.taper_object,o.data.bevel_object)+str([[r(p.co) for p in (s.points or s.bezier_points)] for s in o.data.splines]))
    for x in ex:print('   ',x)
    for m in o.modifiers:
        print('    MOD',m.name,m.type,props(m)); 
        if m.type=='NODES':
            pp=m.properties
            print('      ',[(k,str(getattr(pp,k,None))) for k in dir(pp) if not k.startswith('_')])
            try:print('      IN',[(k,[(j,str(getattr(getattr(pp.inputs,k),j))) for j in dir(getattr(pp.inputs,k)) if not j.startswith('_')]) for k in dir(pp.inputs) if not k.startswith('_')])
            except Exception as ex_:print(ex_)
        if m.type=='HOOK':print('      hook',list(m.vertex_indices)[:20])
    for c in o.constraints:
        print('    CON',c.name,c.type,props(c))
        if c.type=='ARMATURE':print([(t.target.name,t.subtarget) for t in c.targets])
    if o.type=='ARMATURE':
        for b in o.pose.bones:
            print('    BONE',b.name,'par',b.parent.name if b.parent else None,'h',r(b.bone.head_local),'t',r(b.bone.tail_local),'L',r(b.location),'R',b.rotation_mode,r(b.rotation_euler),r(b.rotation_quaternion),'S',r(b.scale),dict(b.items()) if b.keys() else '')
            for c in b.constraints:print('       CON',c.name,c.type,props(c))
    anim(o,o.name)
    if o.data:
        anim(o.data,'data')
        if getattr(o.data,'shape_keys',None):anim(o.data.shape_keys,'key')
