import bpy
objects = bpy.data.objects
left = objects['chair_front'].location.x
step = (objects['chair_front.005'].location.x - left) / 5
for i in range(1, 5):
    for prefix in ('chair_front', 'stand_front'):
        objects[f'{prefix}.{i:03d}'].location.x = left + step * i
carpet = objects['podium_top'].active_material
blue = (0.02, 0.05, 0.25, 1.0)
carpet.diffuse_color = blue
carpet.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = blue
