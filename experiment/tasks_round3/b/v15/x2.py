import bpy; D = bpy.data.objects
D.remove(D['lavender']); e = D.new('lavender', None); bpy.data.collections['plant_library'].objects.link(e)
