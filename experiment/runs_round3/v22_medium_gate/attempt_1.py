import bpy
from mathutils import Vector
row = bpy.data.objects['seats_row1']
controls = [m.offset_object for m in row.modifiers if m.type == 'ARRAY' and m.use_object_offset]
assert sorted(o.name for o in controls) == ['Empty', 'Empty.003']
def vertices():
    obj = row.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [obj.matrix_world @ v.co for v in obj.data.vertices]
before = vertices()
for obj in [row, *controls]:
    obj.location.x -= 0.35
bpy.context.view_layer.update()
after = vertices()
assert len(before) == len(after)
error = max((b-a-Vector((-0.35,0,0))).length for a,b in zip(before,after))
print(len(after), error)
assert error < 0.00001
