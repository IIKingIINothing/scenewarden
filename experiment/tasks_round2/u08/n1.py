import bpy
D=bpy.data.objects; D['HandWinch'].location.x+=1.5; c=D['Heel_E'].constraints[0]; c.from_max_x+=1.5; c.from_min_x+=1.5
