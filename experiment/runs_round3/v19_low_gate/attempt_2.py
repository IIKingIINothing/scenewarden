import bpy
for name in ["Cylinder.004","Cylinder.011","rose_centre_glass","rose_rim","rose_inner_ring","rose_petal.000","rose_petal.001","rose_petal.002","rose_petal.003","rose_petal.004","rose_petal.005","rose_petal.006","rose_petal.007","rose_spoke.000","rose_spoke.001","rose_spoke.002","rose_spoke.003","rose_spoke.004","rose_spoke.005","rose_spoke.006","rose_spoke.007"]:
    bpy.data.objects[name].location.z += .45
