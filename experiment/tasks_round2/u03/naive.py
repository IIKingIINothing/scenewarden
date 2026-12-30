import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy
r = bpy.data.objects['Rig_Digger_1']
bpy.context.view_layer.objects.active = r; bpy.ops.object.mode_set(mode='EDIT')
eb = r.data.edit_bones; s, b = eb['stick'], eb['bucket']; d = (s.tail - s.head).normalized() * .6; L = s.length
bt = b.tail + d; s.tail = s.tail + d; b.tail = bt
bpy.ops.object.mode_set(mode='OBJECT')
st = bpy.data.objects['Stick_1']; st.data = st.data.copy()
for v in st.data.vertices: v.co.y *= (L + .6) / L
st.location.y -= .6
