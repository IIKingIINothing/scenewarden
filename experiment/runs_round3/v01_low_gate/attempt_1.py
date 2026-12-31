import bpy
for name in ["belt_B","end_drum_B","end_drum_B.001","gearmotor_B","leg_B","leg_B.001","leg_B.002","leg_B.003","leg_B.004","siderail_B1","siderail_B2","NurbsPath.004"]:
    bpy.data.objects[name].location.y += 1.5
