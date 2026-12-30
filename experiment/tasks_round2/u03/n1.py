import bpy
s=bpy.data.objects['Stick_1']; s.data=s.data.copy()
for v in s.data.vertices: v.co.y*=1+.6/2.906
