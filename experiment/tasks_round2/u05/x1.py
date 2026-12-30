import bpy
D=bpy.data.objects; D['RoundWindow_1'].matrix_world=__import__('mathutils').Matrix.Translation((-.8,0,0))@D['RoundWindow_1'].matrix_world
c=D['Cylinder.014']; C=bpy.data.collections.new('RoundCutters'); bpy.context.scene.collection.children.link(C); c.modifiers.clear()
for k in range(3):
    n=c.copy(); n.data=c.data.copy(); n.location=(c.location.x-(.8 if k==1 else 0),0,1.9+3.3*k); C.objects.link(n); n.hide_viewport=True
for w in ('StreetWall_Brick','StreetWall_Lining'):
    for m in D[w].modifiers:
        if m.object==c: m.operand_type='COLLECTION'; m.collection=C
bpy.data.objects.remove(c)
