"""Start Blender in the background, one job at a time."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).parent


class BlenderError(Exception):
    """Blender could not finish the job."""


def find(path=None):
    found = path or os.environ.get("SCENEWARDEN_BLENDER") or shutil.which("blender")
    if not found:
        raise BlenderError("Blender was not found. Set SCENEWARDEN_BLENDER to its full path")
    return str(found)


def run(blender, scene, script, args=(), timeout=300, trust=False, cwd=None):
    """Return (exit code, output). Scripts stored inside the scene stay off unless trusted."""
    command = [find(blender), "--background", "--factory-startup",
               "--enable-autoexec" if trust else "--disable-autoexec", str(scene),
               "--python-exit-code", "9", "--python", str(script), "--", *map(str, args)]
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf8",
                              errors="replace", timeout=timeout, cwd=cwd,
                              env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    except FileNotFoundError:
        raise BlenderError(f"Blender was not found at {command[0]}") from None
    except subprocess.TimeoutExpired:
        raise BlenderError(f"Blender did not finish within {timeout} seconds") from None
    return done.returncode, done.stdout + done.stderr


def snapshot(blender, scene, frames=None, timeout=600, trust=False):
    with tempfile.TemporaryDirectory(prefix="scenewarden_") as tmp:
        out = Path(tmp, "snapshot.json")
        args = [out] + ([json.dumps(frames)] if frames else [])
        code, text = run(blender, scene, HERE / "snapshot.py", args, timeout, trust)
        if code or not out.exists():
            raise BlenderError("The scene could not be read:\n" + tail(text))
        return json.loads(out.read_text(encoding="utf8"))


NOISE = ("Blender 5", "Blender 4", "Blender quit", "Read blend", "Saved", "Info:")


def tail(text, lines=40, limit=6000):
    kept = [x for x in text.splitlines() if x.strip() and not x.startswith(NOISE)
            and "| WARNING" not in x and "| Read blend" not in x and "DeprecationWarning" not in x]
    return "\n".join(kept[-lines:])[-limit:]
