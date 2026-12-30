import bpy
bpy.data.objects['RoundWindow_1'].location.x -= 0.8
c=bpy.data.objects['Cylinder.014']
a=c.modifiers['Array']
a.count=2; a.constant_offset_displace=(0,0,6.6)
n=c.copy()  # shares the cutter mesh
n.name='Cylinder.middle'
n.modifiers.remove(n.modifiers['Array'])
n.location=(c.location.x-0.8,c.location.y,c.location.z+3.3)
for col in c.users_collection: col.objects.link(n)
for w in ('StreetWall_Brick','StreetWall_Lining'):
    m=bpy.data.objects[w].modifiers.new('Boolean.004','BOOLEAN')
    m.operation='DIFFERENCE'; m.solver='EXACT'; m.object=n
    m.show_in_editmode=False
