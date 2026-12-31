import bpy
d=bpy.data.objects
cut=d['vessel_R2'].modifiers[0].object
assert cut.name=='Cylinder.015'
assert bpy.context.scene.unit_settings.scale_length==1
for o in [cut,d['sightglass_flange_R2'],d['sightglass_pane_R2']]+[d[f'bolt.{i:03}'] for i in range(8,16)]:
 assert not o.animation_data
 o.location.z+=0.5
