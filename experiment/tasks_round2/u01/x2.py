import bpy
D=bpy.data.objects; b=D['Bumper_B']; b.location.z+=.12
for o in D:
    if o.name.startswith('Suitcase_B'): o.location.z-=.12
e=b.copy(); e.data=b.data.copy(); e.data.bevel_depth=0; e.location.z-=.12; bpy.context.scene.collection.objects.link(e); D['Slats_B'].modifiers['Curve'].object=e
