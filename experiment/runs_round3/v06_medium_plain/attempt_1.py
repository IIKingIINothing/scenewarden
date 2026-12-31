import bpy
d=bpy.data
truck=d.objects['cont_20.008']
assert truck.parent==d.objects['trailer_red']
source=truck.instance_collection
variant=source.copy()
variant.name='LIB_cont_20ft_red_doors'
red=d.materials['door navy'].copy()
red.name='door red'
red.diffuse_color=(0.8,0.05,0.05,1)
base=red.node_tree.nodes['Principled BSDF'].inputs['Base Color']
assert not base.is_linked
base.default_value=red.diffuse_color
for side in 'LR':
    door=source.objects['c20_door_'+side]
    new=door.copy()
    new.material_slots[0].link='OBJECT'
    new.material_slots[0].material=red
    variant.objects.unlink(door)
    variant.objects.link(new)
truck.instance_collection=variant
