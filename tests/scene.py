"""Build one small scene with every kind of dependency SceneWarden should notice.
Usage: blender --background --factory-startup --python tests/scene.py -- OUT.blend"""
import sys

import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, 40


def material(name, color):
    m = bpy.data.materials.new(name)
    if m.node_tree is None:
        m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*color, 1)
    return m


def cube(name, at, size, mat, parent=None, mesh=None):
    if mesh is None:
        x, y, z = (s / 2 for s in size)
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([(i, j, k) for i in (-x, x) for j in (-y, y) for k in (-z, z)], [],
                         [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
        mesh.materials.append(mat)
    o = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(o)
    o.location = at
    bpy.context.view_layer.update()
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
        bpy.context.view_layer.update()
    return o


oak, red = material("Oak", (.4, .25, .1)), material("Red", (.6, .05, .05))
floor = cube("Floor", (0, 0, -.05), (6, 6, .1), oak)
door = cube("Door", (0, 0, 1), (.9, .04, 2), red)
cube("Handle", (.35, -.05, 1), (.1, .04, .03), oak, door)
first = cube("Chair A", (1.5, 0, .25), (.5, .5, .5), red)
cube("Chair B", (2.5, 0, .25), None, None, mesh=first.data)
lamp = cube("Lamp", (-1.5, 0, 1), (.2, .2, .2), oak)
follow = lamp.constraints.new("COPY_LOCATION")
follow.target, follow.use_offset = door, True
rig = bpy.data.objects.new("Rig", None)
scene.collection.objects.link(rig)
rig["open"] = 0.0
flap = cube("Flap", (-2.5, 0, .5), (.4, .04, .4), oak)
curve = flap.driver_add("location", 2).driver
var = curve.variables.new()
var.name, var.type = "x", "SINGLE_PROP"
var.targets[0].id, var.targets[0].data_path = rig, '["open"]'
curve.expression = "0.5 + x * 0.3"
fan = cube("Fan", (0, 2, 2), (1, .1, .02), oak)
for frame, turn in ((1, 0), (40, 3)):
    fan.rotation_euler.z = turn
    fan.keyframe_insert("rotation_euler", index=2, frame=frame)
wall = cube("Wall", (0, 2.5, 1), (4, .2, 2), oak)
hole = cube("Hole", (1, 2.5, 1), (.6, .6, .6), oak)
hole.hide_render = True
hole.display_type = "WIRE"
cut = wall.modifiers.new("Window", "BOOLEAN")
cut.object, cut.operation, cut.solver = hole, "DIFFERENCE", "EXACT"
kit = bpy.data.collections.new("Post kit")
mesh = bpy.data.meshes.new("Post")
mesh.from_pydata([(0, 0, 0), (.1, 0, 0), (0, .1, 0), (0, 0, 1)], [], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (0, 3, 2)])
kit.objects.link(bpy.data.objects.new("Post", mesh))
for i in range(2):
    e = bpy.data.objects.new(f"Post copy {i + 1}", None)
    e.instance_type, e.instance_collection = "COLLECTION", kit
    e.location = (i, -2, 0)
    scene.collection.objects.link(e)
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
