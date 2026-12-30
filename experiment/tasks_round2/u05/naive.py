import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
bpy.data.objects['RoundWindow_1'].location.x -= .8
bpy.data.objects['Cylinder.014'].location.x -= .8
