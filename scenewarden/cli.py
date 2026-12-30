"""Command line: python -m scenewarden COMMAND ..."""
import argparse
import json
from pathlib import Path
import sys

from . import __version__
from .blender import BlenderError
from .job import Job, JobError, inventory
from .scope import ScopeError


def feedback(result, limit=25):
    """What the editor needs to hear to repair the edit."""
    bad = [f for f in result["findings"] if f["violation"]]
    lines = [f"{result['verdict']}: {len(bad)} problem{'s' * (len(bad) != 1)}"]
    lines += [f"  - {f['text']}" for f in bad[:limit]]
    lines += [f"  may break later: {f['text']}" for f in result["findings"] if f["kind"] == "later"]
    if len(bad) > limit:
        lines.append(f"  - and {len(bad) - limit} more")
    lines += [f"  met: {c['text']}" for c in result["expectations"] if c["ok"]]
    lines += [f"  note: {f['text']}" for f in result["findings"] if f["kind"] == "note"][:8]
    if result.get("warning"):
        lines.append(f"  warning: {result['warning']}")
    return "\n".join(lines)


def explain(told, measured):
    """The briefing, and each expectation as it measures right now."""
    lines = ["Know before you edit:"] + [f"  - {t}" for t in told] if told else \
        ["Nothing outside the scope is known to depend on these parts."]
    lines += ["Your expectations, measured on the original:"]
    return "\n".join(lines + [f"  {'already true' if ok else 'not yet true'}: {t}" for ok, t in measured])


def parser():
    top = argparse.ArgumentParser(prog="scenewarden", description="Check AI edits to Blender scenes.")
    top.add_argument("--version", action="version", version=__version__)
    top.add_argument("--blender", help="Path to Blender (or set SCENEWARDEN_BLENDER)")
    sub = top.add_subparsers(dest="command", required=True)
    p = sub.add_parser("begin", help="copy a scene into a new job folder and describe it")
    p.add_argument("scene"); p.add_argument("folder")
    p.add_argument("--request", required=True, help="the edit, in plain words")
    p.add_argument("--max-attempts", type=int, default=5)
    p.add_argument("--trust-scripts", action="store_true", help="let scripts stored in the scene run")
    p = sub.add_parser("list", help="list objects, sharing and dependencies")
    p.add_argument("folder"); p.add_argument("pattern", nargs="?")
    p = sub.add_parser("lock", help="fix what the edit may touch, before editing")
    p.add_argument("folder"); p.add_argument("scope", help="a JSON file")
    p = sub.add_parser("preview", help="show what a scope would touch, without locking it")
    p.add_argument("folder"); p.add_argument("scope", help="a JSON file")
    p = sub.add_parser("amend", help="widen the scope or replace its expectations, on the record")
    p.add_argument("folder"); p.add_argument("scope", help="a JSON file with only what changes")
    p.add_argument("--reason", required=True)
    p = sub.add_parser("inspect", help="run a script that only looks")
    p.add_argument("folder"); p.add_argument("script"); p.add_argument("--original", action="store_true")
    p = sub.add_parser("edit", help="run an edit script, then check the result")
    p.add_argument("folder"); p.add_argument("script")
    p.add_argument("--fresh", action="store_true", help="start again from the original")
    p = sub.add_parser("check", help="check the latest attempt again")
    p.add_argument("folder")
    p = sub.add_parser("review", help="write the page a person reads before deciding")
    p.add_argument("folder"); p.add_argument("--no-pictures", action="store_true")
    for name in ("approve", "reject"):
        p = sub.add_parser(name, help=f"{name} the edit, as a person")
        p.add_argument("folder"); p.add_argument("--by", required=True)
        p.add_argument("--reason", required=True)
        if name == "approve":
            p.add_argument("--output", help="where to save the approved scene")
    p = sub.add_parser("verify", help="confirm that the record is intact")
    p.add_argument("folder")
    sub.add_parser("mcp", help="serve these steps to an AI client over MCP")
    return top


def main(argv=None):
    """Exit codes: 0 done or passed, 1 the edit failed its check, 2 the step could not run."""
    a = parser().parse_args(argv)
    try:
        if a.command == "mcp":
            from .mcp import serve
            serve(a.blender)
            return 0
        if a.command == "begin":
            job = Job.begin(a.scene, a.request, a.folder, a.blender, a.max_attempts, a.trust_scripts)
            print(f"Job ready in {job.folder}. The original will not be changed.")
            return 0
        job = Job(a.folder, a.blender)
        if a.command == "list":
            print(inventory(job.before, a.pattern))
        elif a.command == "lock":
            print(explain(*job.lock(json.loads(Path(a.scope).read_text(encoding="utf8")))))
            print("Scope locked.")
        elif a.command == "preview":
            print(explain(*job.preview(json.loads(Path(a.scope).read_text(encoding="utf8")))))
        elif a.command == "amend":
            job.amend(json.loads(Path(a.scope).read_text(encoding="utf8")), a.reason)
            print("Amended. A person will see this change and its reason.")
        elif a.command == "inspect":
            ok, text = job.inspect(Path(a.script).read_text(encoding="utf8"), a.original)
            print(text)
            return 0 if ok else 2
        elif a.command in ("edit", "check"):
            if a.command == "edit":
                row = job.edit(Path(a.script).read_text(encoding="utf8"), a.fresh)
                if row["output"]:
                    print(row["output"])
                if not row["ok"]:
                    print(f"Attempt {row['number']} stopped with an error and was discarded")
                    return 2
            result = job.check()
            print(feedback(result))
            return result["verdict"] == "FAIL"
        elif a.command == "review":
            from .report import write
            print(write(job, pictures=not a.no_pictures))
        elif a.command in ("approve", "reject"):
            row = job.decide(a.command == "approve", a.by, a.reason, getattr(a, "output", None))
            print(f"Recorded. {'Saved to ' + row['output'] if a.command == 'approve' else 'Nothing was saved.'}")
        elif a.command == "verify":
            problems = job.verify()
            print("\n".join(problems) or "The record is intact")
            return bool(problems)
    except (JobError, ScopeError, BlenderError, OSError, json.JSONDecodeError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2
    return 0
