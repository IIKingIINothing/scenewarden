import bpy
for n in ('Minute_Hand','Vase','Lifeboat_Hull','Hook','Trolley','Tread','Spoke_Reflector','Davit'):
    m=bpy.data.meshes.get(n)
    if m: print(n,[tuple(round(x,4) for x in v.co) for v in m.vertices][:24],len(m.uv_layers),[a.name for a in m.attributes], m.materials[:], m.use_fake_user)
for a in bpy.data.actions: print(a.name,a.users,[(s.identifier,len(s.users())) for s in a.slots])
print([ (l.name,l.type) for l in bpy.data.lights], len(bpy.data.objects), len(bpy.context.view_layer.objects),bpy.context.scene.sync_mode,bpy.context.preferences.filepaths.use_scripts_auto_execute)
