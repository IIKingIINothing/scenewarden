import bpy
from mathutils import Vector

EXTRA = 0.6  # metres

rig = bpy.data.objects["Rig_Digger_1"]
st = bpy.data.objects["Stick_1"]

# 1. Give the yellow digger its own armature so the orange digger is untouched.
new_arm = rig.data.copy()
new_arm.name = "Digger_Yellow"
rig.data = new_arm

# 2. Give the yellow stick its own mesh (the mesh is shared with Stick_2).
st.data = st.data.copy()
st.data.name = "Stick_Yellow"

# 3. Lengthen the stick bone and move the bucket bone with it (it is connected to the stick tail).
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb = new_arm.edit_bones
stick = eb["stick"]
bucket = eb["bucket"]
L0 = (stick.tail - stick.head).length
d = (stick.tail - stick.head).normalized() * EXTRA
bucket.tail = bucket.tail + d
bucket.head = bucket.head + d
print("stick length", L0, "->", (stick.tail - stick.head).length)
print("bucket head", tuple(bucket.head), "stick tail", tuple(stick.tail))
bpy.ops.object.mode_set(mode='OBJECT')

# 4. Stretch the yellow stick mesh along its own length (local Y spans the bone).
me = st.data
for v in me.vertices:
    if v.co.y > 0.5 * L0:
        v.co.y += EXTRA
me.update()
print("stick mesh local Y max", max(v.co.y for v in me.vertices))

# 5. The stick object hangs from the bone tail, so shift its parent inverse back by the same
#    amount to keep the stick object exactly where it was (its pivot stays at the boom end).
from mathutils import Matrix
st.matrix_parent_inverse = Matrix.Translation((0.0, -EXTRA, 0.0)) @ st.matrix_parent_inverse
bpy.context.view_layer.update()
print("Stick_1 world t", tuple(round(x, 4) for x in st.matrix_world.translation))
