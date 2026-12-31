import bpy; D = bpy.data.objects; o = D['seats_row1']
me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; o.location.x -= .35
