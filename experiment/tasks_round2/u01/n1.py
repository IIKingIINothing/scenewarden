import bpy
b=bpy.data.objects['Bumper_B']; b.data=b.data.copy()
for p in b.data.splines[0].points: p.co.z+=.12
