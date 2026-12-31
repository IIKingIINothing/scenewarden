import bpy
D=bpy.data
O=D.objects
names=['Cylinder.015','sightglass_flange_R2','sightglass_pane_R2']+['bolt.%03d'%i for i in range(8,16)]
for n in names: O[n].location.z+=0.5
