import bpy
for name in ["sightglass_pane_R2","sightglass_flange_R2","Cylinder.015","bolt.008","bolt.009","bolt.010","bolt.011","bolt.012","bolt.013","bolt.014","bolt.015"]:
    bpy.data.objects[name].location.z += 0.5
