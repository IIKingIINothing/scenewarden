import bpy
t=bpy.data.objects['cont_20.008']
c=t.instance_collection.copy()
m=bpy.data.materials.new('Plain red doors')
m.diffuse_color=(.8,.05,.05,1)
m.use_nodes=True
m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=m.diffuse_color
for side in 'LR':
 o=c.objects['c20_door_'+side]
 d=o.copy()
 d.material_slots[0].link='OBJECT'
 d.material_slots[0].material=m
 c.objects.unlink(o)
 c.objects.link(d)
t.instance_collection=c
