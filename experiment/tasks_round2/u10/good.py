import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy, math
bpy.data.objects['DeliveryVan'].rotation_euler.z += math.pi
