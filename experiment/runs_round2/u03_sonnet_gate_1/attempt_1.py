import bpy
from mathutils import Matrix
rig=bpy.data.objects['Rig_Digger_1']; st=bpy.data.objects['Stick_1']
bpy.context.scene.frame_set(1)
a=rig.data.copy(); rig.data=a
vl=bpy.context.view_layer
prev=vl.objects.active
vl.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
eb=a.edit_bones
s=eb['stick']; b=eb['bucket']
L=s.length; off=(s.tail-s.head).normalized()*0.6
roll_s,roll_b=s.roll,b.roll
newt=s.tail+off; bt=b.tail+off
b.tail=bt; s.tail=newt; b.head=newt
s.roll,b.roll=roll_s,roll_b
bpy.ops.object.mode_set(mode='OBJECT')
vl.objects.active=prev
me=st.data.copy(); st.data=me
for v in me.vertices:
    if v.co.y>1.5: v.co.y+=0.6
me.update()
# bone children hang from the bone tail: keep the stick's pivot end where it was
st.matrix_parent_inverse=Matrix.Translation((0,-0.6,0))@st.matrix_parent_inverse
