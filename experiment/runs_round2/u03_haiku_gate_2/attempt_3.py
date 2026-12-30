import bpy
from mathutils import Matrix

LEN = 0.6  # metres, 600 mm

rig = bpy.data.objects['Rig_Digger_1']
stick_ob = bpy.data.objects['Stick_1']

# Record where the stick sits now, so its world placement can be kept exactly.
M0 = stick_ob.matrix_world.copy()
basis = stick_ob.matrix_basis.copy()
pi_old = stick_ob.matrix_parent_inverse.copy()

# 1. Give this digger its own armature data, so Rig_Digger_2 keeps the old bones.
rig.data = rig.data.copy()

# 2. Give Stick_1 its own mesh, so Stick_2 keeps the old stick.
stick_ob.data = stick_ob.data.copy()

# 3. Lengthen the stick bone; move the bucket bone with its new end.
bpy.context.view_layer.objects.active = rig
for o in bpy.context.view_layer.objects:
    o.select_set(o == rig)
bpy.ops.object.mode_set(mode='EDIT')
eb = rig.data.edit_bones
st = eb['stick']
bk = eb['bucket']
direction = (st.tail - st.head).normalized()
delta = direction * LEN
st.tail = st.tail + delta
bk.head = st.tail.copy()  # connected: bucket head sits on the new stick end
bk.tail = bk.tail + delta
bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.update()

# 4. Bone parenting attaches an object at the bone's tail, so the stick's
#    origin would slide by the same delta. Re-solve its parent inverse so the
#    stick keeps its world placement (head stays on the boom end).
W_new = stick_ob.matrix_world.copy()
P_new = W_new @ basis.inverted() @ pi_old.inverted()
stick_ob.matrix_parent_inverse = P_new.inverted() @ M0 @ basis.inverted()
bpy.context.view_layer.update()

# 5. Stretch the stick mesh along its own length (local Y is the bone axis).
me = stick_ob.data
top = max(v.co.y for v in me.vertices)
for v in me.vertices:
    if v.co.y > top - 1e-6:
        v.co.y += LEN
me.update()
bpy.context.view_layer.update()

print("stick origin world", tuple(round(c, 4) for c in stick_ob.matrix_world.translation))
print("stick bone length", round(rig.data.bones['stick'].length, 4))
print("bucket head", tuple(round(c, 4) for c in rig.data.bones['bucket'].head_local))
print("Bucket_1 world", tuple(round(c, 4) for c in bpy.data.objects['Bucket_1'].matrix_world.translation))
print("Digger users", rig.data.users, "Stick mesh users", me.users)
