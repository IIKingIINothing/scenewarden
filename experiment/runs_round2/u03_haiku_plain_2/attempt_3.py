import bpy
from mathutils import Matrix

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
old_b_tail = b_bucket.tail_local.copy()
direction = (old_s_tail - old_s_head).normalized()
delta = direction * L

# Keep the bucket object's world transform fixed at rest after its bone moves.
old_bone = b_bucket.matrix_local.copy()
old_mpi = bucket_obj.matrix_parent_inverse.copy()
new_bone = Matrix.Translation(delta) @ old_bone
new_mpi = new_bone.inverted() @ old_bone @ old_mpi

# Stretch the stick mesh along its own length: move the far end only.
for v in me.vertices:
    if v.co.y > 1.0:
        v.co.y += L
me.update()

# Stick tip moves 600 mm along the stick. The bucket bone starts at the stick tip
# and moves with it; its tail moves by the same amount.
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

bucket_obj.matrix_parent_inverse = new_mpi
bpy.context.view_layer.update()

b_stick = arm_obj.data.bones["stick"]
b_bucket = arm_obj.data.bones["bucket"]
print("stick length", round((b_stick.tail_local - b_stick.head_local).length, 4))
print("stick tail", tuple(round(c,4) for c in b_stick.tail_local))
print("bucket head", tuple(round(c,4) for c in b_bucket.head_local), "tail", tuple(round(c,4) for c in b_bucket.tail_local))
print("bucket bone len", round((b_bucket.tail_local - b_bucket.head_local).length, 4))
print("stick mesh ymax", round(max(v.co.y for v in me.vertices), 4))
print("bucket world", tuple(round(c,4) for c in bucket_obj.matrix_world.translation))
print("digger2 stick len", round((bpy.data.objects["Rig_Digger_2"].data.bones["stick"].tail_local - bpy.data.objects["Rig_Digger_2"].data.bones["stick"].head_local).length, 4))
print("bucket world after update", tuple(round(c,4) for c in bucket_obj.matrix_world.translation))
print("tooth11 world", tuple(round(c,4) for c in bpy.data.objects["Tooth_11"].matrix_world.translation))
