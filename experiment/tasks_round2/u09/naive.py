import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
for n in ('PrinterTray', 'Printer'): bpy.data.objects.remove(bpy.data.objects[n])
bpy.data.objects['Display'].location.z += 15
