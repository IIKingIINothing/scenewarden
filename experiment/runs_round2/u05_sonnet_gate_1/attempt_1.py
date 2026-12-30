import bpy
d=bpy.data.objects
src=d['Cylinder.014']
new=src.copy(); new.data=src.data.copy(); new.name='RoundCutter_mid'; new.data.name='RoundCutter_mid'
for c in src.users_collection: c.objects.link(new)
new.modifiers.clear()
new.location.x-=0.8; new.location.z+=3.3
a=src.modifiers[0]; a.count=2; a.constant_offset_displace=(0,0,6.6)
for n in ('StreetWall_Brick','StreetWall_Lining'):
    b=d[n].modifiers.new('Boolean.004','BOOLEAN'); b.operation='DIFFERENCE'; b.solver='EXACT'; b.object=new
    old=d[n].modifiers['Boolean.003']
    for p in ('use_self','use_hole_tolerant','material_mode','double_threshold'):
        if hasattr(old,p): setattr(b,p,getattr(old,p))
d['RoundWindow_1'].location.x-=0.8
