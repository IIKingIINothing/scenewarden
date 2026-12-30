import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
bpy.data.objects['RoundWindow_1'].location.x -= .8
c = bpy.data.objects['Cylinder.014']; c.modifiers.clear()
for k, dx in ((1, -.8), (2, 0)):
    n = c.copy(); n.location.z += 3.3 * k; n.location.x += dx; c.users_collection[0].objects.link(n)
    for w in ('StreetWall_Brick', 'StreetWall_Lining'):
        b = bpy.data.objects[w].modifiers.new('Boolean', 'BOOLEAN'); b.object = n; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
