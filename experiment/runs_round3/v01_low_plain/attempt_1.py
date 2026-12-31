import bpy
for o in [*bpy.data.collections['Line B'].objects,bpy.data.objects['NurbsPath.004']]:
 o.location.y+=1.5
