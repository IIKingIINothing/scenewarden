import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
r = bpy.data.objects['Rig_Digger_1']; p = r.pose.bones['stick']; L = p.bone.length
p.scale.y = (L + .6) / L
r.data.bones['bucket'].inherit_scale = 'NONE'
