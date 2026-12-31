import bpy
for name in ['sightglass_flange_R2','sightglass_pane_R2','Cylinder.015']+[f'bolt.{i:03}' for i in range(8,16)]:
    bpy.data.objects[name].location.z += 0.5
