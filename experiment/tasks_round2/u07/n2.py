import bpy
e=bpy.data.objects['Envelope_Red']; e.data=e.data.copy()
for v in e.data.vertices: v.co.z*=1.2
