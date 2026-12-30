import bpy
from mathutils import Matrix

rig = bpy.data.objects['Rig_Digger_1']
st = bpy.data.objects['Stick_1']

# Give the yellow digger its own armature data and its stick mesh its own mesh,
# so the orange digger (Rig_Digger_2, sharing "Digger") and Stick_2 stay unchanged.
rig.data = rig.data.copy()
st.data = st.data.copy()

# Lengthen the stick mesh 600 mm (scene unit is metres) along its own axis,
# moving only the far end.
for v in st.data.vertices:
    if v.co.y > 2.5:
        v.co.y += 0.6
old_mpi = st.matrix_parent_inverse.copy()

# Lengthen the stick bone at its far end, carrying the bucket bone with it.
bpy.context.view_layer.objects.active = rig
for o in bpy.context.view_layer.objects:
    o.select_set(False)
rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb = rig.data.edit_bones
s = eb['stick']
b = eb['bucket']
ext = (s.tail - s.head).normalized() * 0.6
bh, bt = b.head.copy(), b.tail.copy()
s.tail = s.tail + ext
b.head = bh + ext
b.tail = bt + ext
bpy.ops.object.mode_set(mode='OBJECT')

# Bone parenting places the child at the bone tail, so the stick mesh would
# slide by the extension; cancel that so its root stays at the boom pivot.
st.matrix_parent_inverse = Matrix.Translation((0, -0.6, 0)) @ old_mpi
