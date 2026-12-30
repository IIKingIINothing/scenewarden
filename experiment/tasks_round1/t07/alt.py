import bpy
bpy.data.objects['Mars_Globe'].scale = (0.03,) * 3
for d in bpy.data.objects['Mars_Pointer_Axis'].animation_data.drivers:
    d.driver.expression = 's*frame*0.0018/r+2.70'
