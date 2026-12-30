import bpy
from mathutils import Matrix

L = 0.6  # 600 mm, scene units are metres

arm_obj = bpy.data.objects["Rig_Digger_1"]
stick_obj = bpy.data.objects["Stick_1"]
bucket_obj = bpy.data.objects["Bucket_1"]

# The yellow digger's armature and stick mesh are shared with the orange digger,
# so give digger 1 its own copies before changing anything.
arm_obj.data = arm_obj.data.copy()
arm = arm_obj.data
stick_obj.data = stick_obj.data.copy()
me = stick_obj.data

b_stick = arm.bones["stick"]
b_bucket = arm.bones["bucket"]

direction = (b_stick.tail_local - b_stick.head_local).normalized()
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

# Move the stick tip and the bucket bone (which is connected to it) by the same amount.
b_stick.tail_local = b_stick.tail_local + delta
b_bucket.head_local = b_bucket.head_local + delta
b_bucket.tail_local = b_bucket.tail_local + delta

bucket_obj.matrix_parent_inverse = new_mpi

print("stick length", (b_stick.tail_local - b_stick.head_local).length)
print("bucket head", tuple(round(c,4) for c in b_bucket.head_local), "tail", tuple(round(c,4) for c in b_bucket.tail_local))
print("stick mesh ymax", max(v.co.y for v in me.vertices))
