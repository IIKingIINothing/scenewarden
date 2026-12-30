"""Runs inside Blender: small before or after pictures. Saves no scene.

Usage: blender --background SCENE --python picture.py -- FOLDER PREFIX '["object names"]' [VIEW.json]
The first run writes VIEW.json, and the second reuses it, so both pictures share a camera.
"""
import json
from math import tan
from pathlib import Path
import sys

import bpy
from mathutils import Vector

folder, prefix, names, view = sys.argv[sys.argv.index("--") + 1:]
folder, names, view = Path(folder), json.loads(names), Path(view)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device, scene.cycles.samples, scene.cycles.use_denoising = "CPU", 24, True
scene.cycles.max_bounces = 3
scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = 720, 450, 100
scene.render.image_settings.media_type = "IMAGE"
scene.render.image_settings.file_format = "JPEG"
scene.render.use_compositing = scene.render.use_sequencer = False
if not any(o.type == "LIGHT" for o in scene.objects) or scene.world is None:
    scene.world = bpy.data.worlds.new("SceneWarden light")
    scene.world.color = (.8, .8, .8)

if view.exists():
    plan = json.loads(view.read_text())
else:
    points = [o.matrix_world @ Vector(c) for o in scene.objects if o.name in names and o.visible_get()
              for c in o.bound_box]
    plan = None
    if points:
        low, high = (Vector(f(p[i] for p in points) for i in range(3)) for f in (min, max))
        plan = {"middle": list((low + high) / 2), "radius": max((high - low).length / 2, 1e-3)}
    view.write_text(json.dumps(plan))


def shoot(name, camera):
    scene.camera = camera
    scene.render.filepath = str(folder / f"{prefix}_{name}.jpg")
    bpy.ops.render.render(write_still=True)


if scene.camera:
    shoot("scene", scene.camera)
if plan:
    camera = bpy.data.objects.new("SceneWarden view", bpy.data.cameras.new("SceneWarden view"))
    scene.collection.objects.link(camera)
    towards = Vector((-.55, 1, -.45)).normalized()
    distance = plan["radius"] * 1.9 / tan(camera.data.angle / 2)
    camera.location = Vector(plan["middle"]) - towards * distance
    camera.rotation_euler = towards.to_track_quat("-Z", "Y").to_euler()
    camera.data.clip_start, camera.data.clip_end = distance / 1000, distance * 100
    shoot("close", camera)
