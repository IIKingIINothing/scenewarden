import bpy
from mathutils import Vector, Matrix
D = bpy.data; O = D.objects; S = bpy.context.scene
c = D.collections.new('rack_source'); S.collection.children.link(c); v = O['vial.012']
for q in list(v.users_collection): q.objects.unlink(v)
c.objects.link(v); c.hide_viewport = c.hide_render = True
