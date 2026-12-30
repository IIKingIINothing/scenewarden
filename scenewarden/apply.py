"""Runs inside Blender: execute an edit script, then save the result to a new file.

Usage: blender --background SCENE --python apply.py -- SCRIPT.py [OUT.blend]
With no OUT the script is an inspection, and nothing is saved.
"""
from pathlib import Path
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
source = Path(args[0]).read_text(encoding="utf8")
start = bpy.data.filepath
exec(compile(source, "edit.py", "exec"), {"__name__": "__main__", "bpy": bpy})
if len(args) > 1:
    if bpy.data.filepath != start:
        raise RuntimeError("The script opened or saved another file. Leave saving to SceneWarden")
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    # Data-blocks nobody uses would vanish on save anyway. Paths stay valid from the new folder.
    bpy.ops.wm.save_as_mainfile(filepath=args[1], check_existing=False, copy=True, relative_remap=True)
