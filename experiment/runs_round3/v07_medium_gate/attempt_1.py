import bpy
o=bpy.data.objects['vial.012']
def check():
 bpy.context.view_layer.update()
 return [(i.parent.name,tuple(map(tuple,i.matrix_world))) for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance and i.object.name==o.name]
a=check()
o.hide_viewport=True
o.hide_render=True
b=check()
print(len(a),len(b),a==b,o.visible_get())
