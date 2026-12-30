"""One requested edit, from the untouched original to a person's decision.

The folder holds the original, every attempt, every check, and a ledger in which each line carries
the hash of the line before it, so a record that was altered later no longer adds up.
"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil

from . import __version__, blender, compare, scope as scopes


class JobError(Exception):
    """This step is not possible now. The message says what to do."""


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _hash(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()


class Job:
    def __init__(self, folder, blender_path=None):
        self.folder = Path(folder).resolve()
        self.blender = blender_path
        if not (self.folder / "ledger.jsonl").exists():
            raise JobError(f"{folder} is not a SceneWarden job. Start one with begin")
        self.rows = [json.loads(x) for x in
                     (self.folder / "ledger.jsonl").read_text(encoding="utf8").splitlines()]
        self.info = self.rows[0]

    # record --------------------------------------------------------------------------------------
    @staticmethod
    def begin(scene, request, folder, blender_path=None, max_attempts=5, trust=False):
        scene, folder = Path(scene).resolve(), Path(folder).resolve()
        if scene.suffix != ".blend" or not scene.is_file():
            raise JobError(f"{scene} is not a .blend file")
        if folder.exists() and any(folder.iterdir()):
            raise JobError(f"{folder} already exists. Use a new folder for each edit")
        if not request.strip():
            raise JobError("Say what the edit should do")
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(scene, folder / "original.blend")
        before = blender.snapshot(blender_path, folder / "original.blend", trust=trust)
        (folder / "before.json").write_text(json.dumps(before), encoding="utf8")
        (folder / "ledger.jsonl").touch()
        job = Job.__new__(Job)
        job.folder, job.blender, job.rows, job.info = folder, blender_path, [], {}
        job.log("begin", request=request, scene=str(scene), sha256=digest(scene), trust=trust,
                max_attempts=max_attempts, blender=before["blender"], version=__version__)
        job.info = job.rows[0]
        return job

    def log(self, event, **detail):
        row = {"n": len(self.rows), "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "event": event, **detail, "previous": _hash(self.rows[-1]) if self.rows else None}
        with (self.folder / "ledger.jsonl").open("a", encoding="utf8") as file:
            file.write(json.dumps(row) + "\n")
        self.rows.append(row)
        return row

    def last(self, *events):
        return next((r for r in reversed(self.rows) if r["event"] in events), None)

    def verify(self):
        """Problems with the record. An empty list means every hash and file still agrees."""
        problems = [f"Line {i} does not follow line {i - 1}" for i in range(1, len(self.rows))
                    if self.rows[i]["previous"] != _hash(self.rows[i - 1])]
        if digest(self.folder / "original.blend") != self.info["sha256"]:
            problems.append("original.blend is not the file this job started from")
        for r in self.rows:
            if r["event"] == "attempt" and r["ok"] and \
                    digest(self.folder / r["file"]) != r["sha256"]:
                problems.append(f"{r['file']} changed after it was recorded")
        return problems

    # steps ---------------------------------------------------------------------------------------
    @property
    def before(self):
        return json.loads((self.folder / "before.json").read_text(encoding="utf8"))

    @property
    def scope(self):
        """The scope in force. Once amended after an edit it says so, and a PASS becomes a REVIEW."""
        row = self.last("scope", "amend")
        if not row:
            return None
        return {**row["scope"], "amended": True} if row["event"] == "amend" else row["scope"]

    def open(self):
        done = self.last("approve", "reject")
        if done:
            raise JobError(f"This job was already closed: {done['event']}")

    def prepare(self, clean):
        """Read any extra frames the expectations need, then measure every expectation now."""
        before = self.before
        frames = [f for f in scopes.extra_frames(clean) if str(f) not in before["posed"]]
        if frames:
            wanted = sorted({*map(int, before["posed"]), *frames})
            before = blender.snapshot(self.blender, self.folder / "original.blend", wanted,
                                      trust=self.info["trust"])
            (self.folder / "before.json").write_text(json.dumps(before), encoding="utf8")
        return before, [compare.expectation(e, before, before) for e in clean["expect"]]

    def preview(self, scope):
        """What a scope means before it is locked: hidden links, and each promise as measured now."""
        clean = scopes.validate(scope, self.before)
        before, measured = self.prepare(clean)
        return compare.briefing(before, clean), measured

    def lock(self, scope):
        """Fix what the edit may touch before anything is edited."""
        self.open()
        if self.scope:
            raise JobError("The scope is already locked. Use amend, which marks the edit for review")
        clean = scopes.validate(scope, self.before)
        before, measured = self.prepare(clean)
        if all(ok for ok, _ in measured):
            raise JobError("Every expectation is already true before the edit, so they cannot show "
                           "that it happened:\n" + "\n".join(t for _, t in measured))
        self.log("scope", scope=clean)
        return compare.briefing(before, clean), measured

    def amend(self, more, reason):
        """Widen the scope or replace the expectations, on the record. A person sees every amendment."""
        self.open()
        if not self.scope:
            raise JobError("Lock a scope first")
        if not reason.strip():
            raise JobError("An amendment needs a reason")
        if not isinstance(more, dict) or set(more) - {"schema", "change", "add", "remove", "expect"}:
            raise JobError("An amendment may hold change, add, remove and expect")
        clean = scopes.merge(self.scope, more, self.before)
        self.prepare(clean)
        return self.log("amend", scope=clean, added={k: v for k, v in more.items() if k != "schema"},
                        reason=reason)

    def current(self):
        row = next((r for r in reversed(self.rows) if r["event"] == "attempt" and r["ok"]), None)
        return self.folder / (row["file"] if row else "original.blend")

    def inspect(self, code, original=False):
        """Run code that only looks. Whatever it changes is thrown away."""
        script = self.folder / "inspect.py"
        script.write_text(code, encoding="utf8")
        source = self.folder / "original.blend" if original else self.current()
        status, text = blender.run(self.blender, source, blender.HERE / "apply.py", [script],
                                   trust=self.info["trust"], cwd=self.folder)
        return status == 0, blender.tail(text, 200, 12000)

    def edit(self, code, fresh=False):
        """Run an edit on the latest good attempt, or on the original when fresh."""
        self.open()
        if not self.scope:
            raise JobError("Lock a scope before editing")
        number = sum(r["event"] == "attempt" for r in self.rows) + 1
        if number > self.info["max_attempts"]:
            raise JobError("No attempts are left. Submit the best one or leave the original as it is")
        source = self.folder / "original.blend" if fresh else self.current()
        script, out = self.folder / f"attempt_{number}.py", self.folder / f"attempt_{number}.blend"
        script.write_text(code, encoding="utf8")
        status, text = blender.run(self.blender, source, blender.HERE / "apply.py", [script, out],
                                   trust=self.info["trust"], cwd=self.folder)
        ok = status == 0 and out.exists()
        self.log("attempt", number=number, source=source.name, script=script.name, ok=ok,
                 file=out.name if ok else None, sha256=digest(out) if ok else None,
                 output=blender.tail(text))
        return self.rows[-1]

    def check(self):
        """Compare the latest attempt with the original. The answer is stored beside it."""
        if not self.scope:
            raise JobError("Lock a scope first")
        current = self.current()
        if current.name == "original.blend":
            raise JobError("There is no edit to check yet")
        number = sum(r["event"] == "amend" for r in self.rows)
        stored = current.with_suffix(f".check{number or ''}.json")
        if stored.exists():
            return json.loads(stored.read_text(encoding="utf8"))
        before = self.before
        after = blender.snapshot(self.blender, current, sorted(map(int, before["posed"])),
                                 trust=self.info["trust"])
        result = compare.review(before, after, self.scope)
        if after["scripts_blocked"] or before["scripts_blocked"]:
            result["warning"] = "Scripts stored in this scene were blocked, so some motion was not tested"
        stored.write_text(json.dumps(result, indent=1), encoding="utf8")
        self.log("check", file=current.name, verdict=result["verdict"], violations=result["violations"],
                 sha256=digest(stored))
        return result

    def decide(self, approve, by, reason, output=None):
        """A person's decision. The original file is never overwritten."""
        self.open()
        if not by.strip() or not reason.strip():
            raise JobError("A decision needs a name and a one sentence reason")
        problems = self.verify()
        if problems:
            raise JobError("The record does not add up: " + "; ".join(problems))
        if not approve:
            return self.log("reject", by=by, reason=reason)
        result = self.check()
        source = Path(self.info["scene"])
        output = Path(output).resolve() if output else source.with_name(f"{source.stem}_edited.blend")
        if output.exists():
            raise JobError(f"{output} already exists")
        shutil.copy2(self.current(), output)
        return self.log("approve", by=by, reason=reason, file=self.current().name, output=str(output),
                        verdict=result["verdict"], overrode_checker=result["verdict"] == "FAIL")


def inventory(before, pattern=None):
    """A short plain list of what is in the scene and who depends on whom."""
    from .compare import Review, label
    users = Review._users(before)
    rows, now = [], before["posed"][str(before["frame"])]
    for name, data in before["stored"].items():
        if not name.startswith("object:") or pattern and not scopes.matches(name, pattern):
            continue
        bits = []
        if name in now:
            low, high = now[name]["box"]
            bits.append("size " + "x".join(f"{h - l:.3f}" for l, h in zip(low, high)))
            bits.append("at " + ",".join(f"{c:.3f}" for c in now[name]["at"][0]))
        if data.get("parent"):
            bits.append(f"parent {label(data['parent']['ref'])}")
        mine = data.get("data")
        if mine:
            shared = len(users(mine["ref"])) - 1
            if shared > 0:
                bits.append(f"shares {label(mine['ref'])} with {shared} others")
        mats = {v["ref"] for p, v in data.items() if p.startswith("material_slots") and v}
        for m in sorted(mats):
            bits.append(f"{label(m)} (used by {len(users(m))})")
        kinds = sorted({p.split("[")[1].split("]")[0] for p in data if p.startswith("constraints[")})
        bits += [f"constraint {k}" for k in kinds]
        bits += [f"modifier {k}" for k in sorted({p.split("[")[1].split("]")[0] for p in data
                                                   if p.startswith("modifiers[")})]
        if any(v == "(animated or driven)" for v in data.values()):
            bits.append("animated or driven")
        followers = before["responses"].get(name, {})
        if followers:
            some = ", ".join(map(label, list(followers)[:4]))
            bits.append(f"moves {len(followers)}: {some}{'...' if len(followers) > 4 else ''}")
        rows.append(f"{label(name)}: {'; '.join(bits)}")
    return "\n".join(rows)
