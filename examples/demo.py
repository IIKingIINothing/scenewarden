"""Run one edit from request to review page. python3 examples/demo.py FOLDER"""
import subprocess
import sys
from pathlib import Path

here, job = Path(__file__).resolve().parent, sys.argv[1]


def step(*words):
    print("\n$ scenewarden", " ".join(Path(w).name if "/" in w or "\\" in w else w for w in words), flush=True)
    return subprocess.run([sys.executable, "-m", "scenewarden", *words], cwd=here.parent).returncode


step("begin", str(here / "sideboard.blend"), job, "--request", "Make the hinged door 5 cm narrower at its free edge")
step("preview", job, str(here / "scope.json"))
step("lock", job, str(here / "scope.json"))
step("edit", job, str(here / "quick.py"))
step("edit", job, str(here / "careful.py"), "--fresh")
sys.exit(step("review", job))
