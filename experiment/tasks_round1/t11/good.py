import bpy
bpy.data.materials['Dial_Enamel'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .74, .58, 1)
for v in bpy.data.meshes['Minute_Hand'].vertices: v.co.z *= 1.4 / 1.2
