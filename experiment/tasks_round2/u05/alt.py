import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
bpy.data.objects['RoundWindow_1'].location.x -= .8
c = bpy.data.objects['Cylinder.014']; dg = bpy.context.evaluated_depsgraph_get()
me = bpy.data.meshes.new_from_object(c.evaluated_get(dg)); c.modifiers.clear(); c.data = me
for v in me.vertices:
    if 2.0 < v.co.z < 4.5: v.co.x -= .8
