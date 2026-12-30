import bpy
from mathutils import Vector, Matrix
O=bpy.data.objects
rig=O['Rig_Digger_1']; st=O['Stick_1']
rig.data=rig.data.copy(); rig.data.name='Digger 1 long stick'
st.data=st.data.copy(); st.data.name='Stick 1 long'
for v in st.data.vertices:
    if v.co.y>1.5: v.co.y+=0.6
st.data.update()
st.matrix_parent_inverse=Matrix.Translation((0,-0.6,0))@st.matrix_parent_inverse
bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
eb=rig.data.edit_bones
d=(eb['stick'].tail-eb['stick'].head).normalized()*0.6
bk=eb['bucket']; h=bk.head.copy(); t=bk.tail.copy(); roll=bk.roll
eb['stick'].tail=eb['stick'].tail+d
bk.head=h+d; bk.tail=t+d; bk.roll=roll
bpy.ops.object.mode_set(mode='OBJECT')
