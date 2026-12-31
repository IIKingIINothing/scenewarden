import bpy
o=bpy.data.objects['cont_20.008']
c=o.instance_collection.copy()
c.name='Red load'
m=bpy.data.materials['door navy'].copy()
m.name='Door red'
m.diffuse_color=(.8,.05,.05,1)
s=m.node_tree.nodes.get('Principled BSDF').inputs['Base Color']
assert not s.is_linked
s.default_value=m.diffuse_color
for side in 'LR':
    a=c.objects['c20_door_'+side]
    b=a.copy()
    b.name='red_door_'+side
    b.material_slots[0].link='OBJECT'
    b.material_slots[0].material=m
    c.objects.unlink(a)
    c.objects.link(b)
o.instance_collection=c
