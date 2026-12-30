import bpy
from mathutils import Matrix, Vector

L = 0.6  # 600 mm, scene units are metres

arm_obj = bpy.data.objects["Rig_Digger_1"]
stick_obj = bpy.data.objects["Stick_1"]
bucket_obj = bpy.data.objects["Bucket_1"]

# The yellow digger's armature and stick mesh are shared with the orange digger,
# so give digger 1 its own copies before changing anything.
arm_obj.data = arm_obj.data.copy()
stick_obj.data = stick_obj.data.copy()
me = stick_obj.data

b_stick = arm_obj.data.bones["stick"]
b_bucket = arm_obj.data.bones["bucket"]
old_s_head = b_stick.head_local.copy()
old_s_tail = b_stick.tail_local.copy()
old_b_head = b_bucket.head_local.copy()
old_b_tail = b_bucket.tail_local.copy()
Ls_old = (old_s_tail - old_s_head).length
Lb = (old_b_tail - old_b_head).length
direction = (old_s_tail - old_s_head).normalized()
delta = direction * L

old_s_mat = b_stick.matrix_local.copy()
old_b_mat = b_bucket.matrix_local.copy()
new_s_mat = old_s_mat  # stick keeps its head and orientation
new_b_mat = Matrix.Translation(delta) @ old_b_mat

# Objects bone-parented to a bone sit at its tail (head_tail factor 1.0), so the
# stick's parent point moves with its tail. Recompute its parent-inverse so the
# stick object stays exactly where it is at rest.
def tail_point(mat, length):
    return mat @ Matrix.Translation(Vector((0.0, length, 0.0)))

old_s_par = tail_point(old_s_mat, Ls_old)
new_s_par = tail_point(new_s_mat, Ls_old + L)
stick_mpi = new_s_par.inverted() @ old_s_par @ stick_obj.matrix_parent_inverse.copy()

# The bucket keeps its offset from its own bone, and its bone moves with the stick tip,
# so the bucket's parent-inverse is unchanged and the bucket moves by the same 600 mm.
bucket_mpi = bucket_obj.matrix_parent_inverse.copy()

# Stretch the stick mesh along its own length: move the far end only.
for v in me.vertices:
    if v.co.y > 1.0:
        v.co.y += L
me.update()

# Stick tip moves 600 mm along the stick; the bucket bone starts at the stick tip
# and its tail moves by the same amount. Done in edit mode.
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active = arm_obj
arm_obj.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb_stick = arm_obj.data.edit_bones["stick"]
eb_bucket = arm_obj.data.edit_bones["bucket"]
eb_stick.tail = old_s_tail + delta
eb_bucket.head = old_s_tail + delta
eb_bucket.tail = old_b_tail + delta
bpy.ops.object.mode_set(mode='OBJECT')

stick_obj.matrix_parent_inverse = stick_mpi
bucket_obj.matrix_parent_inverse = bucket_mpi
bpy.context.view_layer.update()

# Checks
b_stick = arm_obj.data.bones["stick"]
b_bucket = arm_obj.data.bones["bucket"]
print("stick length", round((b_stick.tail_local - b_stick.head_local).length, 4))
print("bucket bone len", round((b_bucket.tail_local - b_bucket.head_local).length, 4))
print("stick mesh ymax", round(max(v.co.y for v in me.vertices), 4))
print("stick world at rest", tuple(round(c,4) for c in stick_obj.matrix_world.translation))
print("bucket world at rest", tuple(round(c,4) for c in bucket_obj.matrix_world.translation))
print("digger2 stick len", round((bpy.data.objects["Rig_Digger_2"].data.bones["stick"].tail_local - bpy.data.objects["Rig_Digger_2"].data.bones["stick"].head_local).length, 4))
