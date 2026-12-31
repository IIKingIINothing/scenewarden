import bpy
s=bpy.context.scene.objects
b=s['batten_3']
b.location.z-=1.2
for i in range(6,9):
 s[f'rope.{i:03}'].modifiers['Hook'].object.location.z-=1.2
