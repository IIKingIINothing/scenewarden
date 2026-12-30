import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
e = bpy.data.objects['Envelope_Red']; e.scale.z *= 1.2
