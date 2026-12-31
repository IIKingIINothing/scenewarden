import bpy
target=bpy.data.objects['cont_20.008']
variant=target.instance_collection.copy()
variant.name='Red lorry container'
red=bpy.data.materials['door navy'].copy()
red.name='Door red'
rgba=(.8,.05,.05,1)
red.diffuse_color=rgba
red.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=rgba
for side in 'LR':
    old=variant.objects['c20_door_'+side]
    door=old.copy()
    door.name='Red lorry door '+side
    door.material_slots[0].link='OBJECT'
    door.material_slots[0].material=red
    variant.objects.unlink(old)
    variant.objects.link(door)
target.instance_collection=variant
