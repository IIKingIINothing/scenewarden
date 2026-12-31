"""Compare two snapshots under a scope. Pure Python, no Blender needed.

A finding is a violation (blocks the edit) or a note (shown to the reviewer).
"""
from collections import defaultdict
import math
import re

from .scope import full, matches

TOLERANCE_M = 1e-4
ORDER = ["unmet", "outside", "shared", "relation", "side_effect", "broken", "added", "removed", "later", "note"]

ASPECT_OF = (  # first match wins, on the start of a stored path of an object
    (("location", "rotation_", "scale", "delta_", "matrix_parent_inverse", "lock_"), "transform"),
    (("parent", "constraints", "track_axis", "up_axis", "use_parent"), "relations"),
    (("modifiers", "vertex_groups", "weights", "particle_systems"), "modifiers"),
    (("material_slots",), "material"),
    (("animation_data", '["'), "animation"),
    (("hide_", "visible_", "is_holdout", "is_shadow_catcher", "display_", "show_"), "visibility"),
    (("data",), "geometry"),
)
GEOMETRY = {"mesh", "curve", "curves", "meta", "metaball", "lattice", "volume", "pointcloud",
            "armature", "camera", "light", "lightprobe", "speaker", "font", "key", "greasepencil"}
MATERIAL = {"material", "texture", "image", "node_tree", "nodetree"}


def aspect(path):
    for starts, name in ASPECT_OF:
        if path.startswith(starts):
            return name
    return "settings"


def show(value):
    if isinstance(value, dict) and "ref" in value:
        return value["ref"].split(":", 1)[1]
    text = "nothing" if value is None else str(value)
    return text if len(text) < 70 else text[:67] + "..."


def close(a, b):
    """Equal apart from the rounding of 32 bit numbers."""
    if type(a) in (int, float) and type(b) in (int, float):
        return math.isclose(a, b, rel_tol=2e-6, abs_tol=2e-6)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(map(close, a, b))
    return a == b


def near(a, b, tolerance):
    return all(math.dist(p, q) <= tolerance for p, q in zip(a, b, strict=True))


def stem(name):
    return re.sub(r"[\s._-]*\d+$", "", re.sub(r"\.\d{3,}$", "", name))


def label(name):
    kind, _, rest = name.partition(":")
    return rest if kind == "object" else f"{kind} {rest}"


class Review:
    def __init__(self, before, after, scope):
        self.before, self.after, self.scope = before, after, scope
        self.findings, self.checks = [], []
        self.users_before, self.users_after = (self._users(s) for s in (before, after))
        self.objects = [n for n in before["stored"] if n.startswith("object:")]
        self.touched = set()  # objects whose own settings changed, in or out of scope

    # helpers -------------------------------------------------------------------------------------
    @staticmethod
    def _users(snap):
        """Objects that show each data-block, directly or through materials, groups and shape keys."""
        back = defaultdict(set)
        for user, refs in snap["links"].items():
            for path, target in refs:
                if user.startswith("object:") and target.startswith("object:"):
                    continue  # parents and targets are relations, handled by responses
                if not user.startswith(("scene:", "collection:")):
                    back[target].add(user)

        def objects(name):
            found, todo, seen = set(), [name], set()
            while todo:
                for u in back[todo.pop()] - seen:
                    seen.add(u)
                    (found.add if u.startswith("object:") else todo.append)(u)
            return found
        return objects

    def add(self, kind, name, text, **detail):
        self.findings.append({"kind": kind, "violation": kind not in ("note", "later"), "name": name,
                              "text": text, **detail})

    def allows(self, name, *aspects):
        return any(matches(name, c["name"]) and ({"any", *aspects} & set(c["aspects"]))
                   for c in self.scope["change"])

    def allows_shared(self, name):
        return any(matches(name, c["name"]) and c["shared"] for c in self.scope["change"])

    def new_ok(self, name):
        return any(matches(name, a["name"]) for a in self.scope["add"])

    def gone_ok(self, name):
        return any(matches(name, r) for r in self.scope["remove"])

    # layers --------------------------------------------------------------------------------------
    def run(self):
        self.members()
        self.settings()
        self.world()
        self.relations()
        self.integrity()
        for item in self.scope["expect"]:
            ok, text = expectation(item, self.before, self.after)
            self.checks.append({"ok": ok, "text": text, "expect": item})
            if not ok:
                self.add("unmet", full(item.get("object", item.get("block", ""))), text)
        self.findings.sort(key=lambda f: (ORDER.index(f["kind"]), f["name"]))
        bad = sum(f["violation"] for f in self.findings)
        verdict = "FAIL" if bad else "REVIEW" if self.scope.get("amended") else "PASS"
        return {"verdict": verdict, "violations": bad,
                "findings": self.findings, "expectations": self.checks}

    def members(self):
        old, new = self.before["stored"], self.after["stored"]
        added = [n for n in new if n not in old]
        for name in added:
            if name.startswith("object:"):
                if not self.new_ok(name):
                    self.add("added", name, f"{label(name)} was added, which the scope does not allow")
                else:
                    self.add("note", name, f"{label(name)} was added")
        for rule in self.scope["add"]:
            count = sum(matches(n, rule["name"]) for n in added)
            if count > rule["max"]:
                self.add("added", full(rule["name"]), f"{count} items match {rule['name']}, "
                         f"but at most {rule['max']} may be added")
        for name in old:
            if name in new:
                continue
            if name.startswith("object:"):
                kind = "note" if self.gone_ok(name) else "removed"
                self.add(kind, name, f"{label(name)} was removed" +
                         ("" if kind == "note" else ", which the scope does not allow"))
            elif not self.gone_ok(name):
                # Losing an unused data-block matters less than losing one an untouched object shows
                users = {u for u in self.users_before(name) if u in new and not self.any_change_ok(u)}
                if users:
                    self.add("removed", name, f"{label(name)} was removed while "
                             f"{', '.join(map(label, sorted(users)[:4]))} still used it")
                else:
                    self.add("note", name, f"{label(name)} is no longer in the file")

    def any_change_ok(self, name):
        return self.gone_ok(name) or any(matches(name, c["name"]) for c in self.scope["change"])

    def settings(self):
        old, new = self.before["stored"], self.after["stored"]
        for name in old:
            if name not in new or old[name] == new[name]:
                continue
            a, b = old[name], new[name]
            paths = [p for p in {**a, **b} if not close(a.get(p, "(absent)"), b.get(p, "(absent)"))]
            kind = name.split(":")[0]
            if not paths:
                continue
            if kind == "object":
                self.touched.add(name)
                groups = defaultdict(list)
                for p in paths:
                    for part in self.swapped(a, b) if p == "data" else [aspect(p)]:
                        groups[part].append(p)
                for part, items in groups.items():
                    if all(p.startswith('["') for p in items) and self.allows(name, "settings", "animation"):
                        continue  # a custom property may be listed as either
                    if not self.allows(name, part):
                        self.outside(name, part, items, a, b)
            elif kind == "collection":
                self.collection(name, paths, a, b)
            elif kind == "scene":
                self.scene(name, paths, a, b)
            else:
                self.data(name, kind, paths, a, b)

    def swapped(self, a, b):
        """An object was given other data. An identical copy is no change, only independence."""
        old = self.before["stored"].get((a.get("data") or {}).get("ref"), {})
        new = self.after["stored"].get((b.get("data") or {}).get("ref"), {})
        parts = {"material" if p.startswith("material") else "geometry" for p in {**old, **new}
                 if not close(old.get(p), new.get(p))}
        return sorted(parts)

    def outside(self, name, part, paths, a, b, why=""):
        shown = [f"{p}: {show(a.get(p, '(absent)'))} to {show(b.get(p, '(absent)'))}" for p in paths[:3]]
        more = f" and {len(paths) - 3} more" if len(paths) > 3 else ""
        self.add("outside", name, f"{label(name)} had its {part} changed, which the scope does not "
                 f"allow{why} ({'; '.join(shown)}{more})", aspect=part, paths=paths[:20])

    def collection(self, name, paths, a, b):
        for p in paths:
            inner = p.partition("[")[2].rstrip("]") if p.startswith("objects[") else None
            if inner is None:
                if not self.allows(name, "settings", "collection"):
                    self.outside(name, "settings", [p], a, b)
            elif inner in self.before["stored"] and inner in self.after["stored"] \
                    and not self.allows(inner, "collection") and not self.allows(name, "collection"):
                verb = "left" if p in a else "entered"
                self.add("outside", inner, f"{label(inner)} {verb} {label(name)}, which the scope "
                         "does not allow", aspect="collection")

    def scene(self, name, paths, a, b):
        play = [p for p in paths if p in ("frame_current", "frame_subframe", "frame_float",
                                          "frame_current_final")]
        rest = [p for p in paths if p not in play and not p.startswith("collection.objects[")
                and not p.startswith("collection.children[")]
        if play:
            self.add("note", name, "The playhead moved to another frame")
        self.collection(name, [p.removeprefix("collection.") for p in paths
                               if p.startswith("collection.objects[")],
                        {k.removeprefix("collection."): v for k, v in a.items()},
                        {k.removeprefix("collection."): v for k, v in b.items()})
        if rest and not self.allows(name, "settings"):
            self.outside(name, "settings", rest, a, b)

    def data(self, name, kind, paths, a, b):
        """A mesh, material, action and so on. Everything that shows it must be in scope."""
        part = "geometry" if kind in GEOMETRY else "material" if kind in MATERIAL else \
            "animation" if kind == "action" else "settings"
        if part == "geometry" and all(p.startswith("materials[") for p in paths):
            part = "material"
        users = {u for u in self.users_before(name) | self.users_after(name)
                 if u in self.before["stored"] and u in self.after["stored"]}
        if self.allows_shared(name):
            self.add("note", name, f"{label(name)} changed for all {len(users)} objects that use it")
            return
        strangers = sorted(u for u in users if not self.allows(u, part))
        if strangers and len(strangers) < len(users) or strangers and self.any_change_ok(name):
            self.add("shared", name, f"{label(name)} was changed, and it is also used by "
                     f"{', '.join(map(label, strangers[:4]))}"
                     f"{f' and {len(strangers) - 4} more' if len(strangers) > 4 else ''}, outside the "
                     "scope. Give the edited object its own copy", users=strangers, paths=paths[:20])
        elif strangers or not users and not self.allows(name, part):
            self.outside(name, part, paths, a, b,
                         f", used by {', '.join(map(label, strangers[:4]))}" if strangers else "")

    def upstream(self, name):
        """Objects this one depended on in the original, through any chain of references."""
        found, todo = set(), [name]
        while todo:
            for path, target in self.before["links"].get(todo.pop(), []):
                if target not in found and not target.startswith(("scene:", "collection:")):
                    found.add(target)
                    todo.append(target)
        return found - {name}

    def world(self):
        """Did anything end up somewhere else, or look different, without being asked to?"""
        frames = [f for f in self.before["posed"] if f in self.after["posed"]]
        reported = {f["name"] for f in self.findings if f["violation"]}
        shared_users = {u for f in self.findings for u in f.get("users", [])}
        for name in self.objects:
            if name not in self.after["stored"]:
                continue
            worst, shape, hidden, where, shown = 0, False, False, None, set()
            for f in frames:
                a, b = self.before["posed"][f].get(name), self.after["posed"][f].get(name)
                if a is None or b is None:
                    hidden |= (a is None) != (b is None)
                    continue
                move = max(math.dist(p, q) for p, q in zip(a["at"], b["at"]))
                for bone, tips in a.get("bones", {}).items():
                    if bone in b.get("bones", {}):
                        move = max(move, *(math.dist(p, q) for p, q in zip(tips, b["bones"][bone])))
                if move > worst:
                    worst, where = move, f
                shape |= not alike(a.get("shape"), b.get("shape"))
                one, two = a.get("copies", {}), b.get("copies", {})
                if worst <= TOLERANCE_M:  # an instancer that moved takes everything it shows along
                    shown |= {n for n in {**one, **two} if not alike(one.get(n), two.get(n))}
                hidden |= a["hidden"] != b["hidden"]
            if shown and not self.allows(name, "geometry", "settings") and not any(map(self.allows_shared, shown)):
                self.add("shared", name, f"{label(name)} shows copies of {', '.join(map(label, sorted(shown)[:4]))}, "
                         "which changed there too. Give the edited place its own copy")
            if worst <= TOLERANCE_M and not shape and not hidden:
                continue
            causes = {u for u in self.upstream(name) if u in self.touched or u not in self.after["stored"]
                      or self.before["stored"].get(u) != self.after["stored"].get(u)}
            carried = causes and name not in self.touched and all(
                self.any_change_ok(c) or not c.startswith("object:") for c in causes)
            say = []
            if worst > TOLERANCE_M and not self.allows(name, "transform", "animation", "relations"):
                say.append(f"ended up {worst * 1000:.1f} mm from where it was" +
                           (f" at frame {where}" if len(frames) > 1 else ""))
            if shape and not self.allows(name, "geometry", "modifiers"):
                say.append("changed shape")
            if hidden and not self.allows(name, "visibility"):
                say.append("became hidden or visible")
            if not say or name in reported or name in shared_users:
                continue
            text = f"{label(name)} {' and '.join(say)}"
            drivers = ", ".join(label(c) for c in sorted(causes) if c.startswith("object:"))
            if carried and drivers:
                self.add("note", name, f"{text}, carried along by {drivers} as in the original")
            else:
                self.add("side_effect", name, f"{text}, which the scope does not allow")

    def relations(self):
        """Nudge tests: does everything that followed something still follow it the same way?"""
        old, new = self.before["responses"], self.after["responses"]
        for control, rows in old.items():
            owner = control.split("|")[0]
            title = label(owner) + (f" {control.split('|', 1)[1]}" if "|" in control else "")
            if owner not in self.after["stored"]:
                for name, row in rows.items():
                    if name in self.after["stored"] and name != owner and \
                            not self.allows(name, "relations", "transform", "modifiers"):
                        self.add("relation", name, f"{label(name)} used to follow {title}, "
                                 "which is gone", control=control)
                continue
            now = new.get(control, {})
            steady = owner not in self.touched
            for name in {**rows, **now}:
                if name not in self.after["stored"] or name not in self.before["stored"]:
                    continue
                if self.allows(name, "relations", "modifiers") or \
                        self.allows(owner, "relations", "modifiers") and name == owner:
                    continue
                a, b = rows.get(name), now.get(name)
                if a and not b:
                    text = f"no longer follows {title}"
                elif b and not a:
                    text = f"now moves with {title}, and did not before"
                elif a[0] == "rigid" and b[0] != "rigid":
                    text = f"no longer moves rigidly with {title}"
                elif a[0] != "rigid" and b[0] == "rigid":
                    text = f"now moves rigidly with {title}, and did not before"
                elif a[0] == "part" and steady and not self.allows(name, "transform") and any(
                        abs(p - q) > max(TOLERANCE_M, .02 * max(p, q)) for p, q in zip(a[1:], b[1:])):
                    text = f"responds differently to {title}"
                else:
                    continue
                self.add("relation", name, f"{label(name)} {text}", control=control)
        self.siblings()
        merged, seen = [], {}
        for f in self.findings:  # one line for a part, however many controls it answers to
            if f["kind"] == "relation":
                if f["name"] in seen:
                    seen[f["name"]]["also"] = seen[f["name"]].get("also", 0) + 1
                    continue
                seen[f["name"]] = f
            merged.append(f)
        for f in seen.values():
            if f.get("also"):
                f["text"] += f" (and {f['also']} more changed link{'s' * (f['also'] > 1)})"
        self.findings = merged

    def siblings(self):
        """A new part named like existing ones that all follow something, and that follows nothing."""
        follows = lambda rows, name: {c for c, r in rows.items() if name in r}
        for name in self.after["stored"]:
            if not name.startswith("object:") or name in self.before["stored"] or follows(self.after["responses"], name):
                continue
            alike_names = [n for n in self.objects if stem(n) == stem(name)]
            if alike_names and all(follows(self.before["responses"], n) for n in alike_names):
                control = sorted(follows(self.before["responses"], alike_names[0]))[0]
                self.add("later", name, f"{label(name)} follows nothing, while {label(alike_names[0])} follows "
                         f"{label(control.split('|')[0])}. It may be left behind when that moves")

    def integrity(self):
        for text in self.after["broken"]:
            if text not in self.before["broken"]:
                self.add("broken", text.split(" driver")[0].split(" constraint")[0].split(" modifier")[0],
                         f"New broken link: {text.replace('object:', '')}")


def alike(a, b):
    if a is None or b is None:
        return a is b
    return len(a) == len(b) and all(math.isclose(x, y, rel_tol=1e-4, abs_tol=TOLERANCE_M)
                                    for x, y in zip(a, b))


def expectation(e, before, after):
    """Return (met, one plain sentence with the measured value)."""
    kind, name = e["type"], full(e.get("object", ""))
    tolerance = e.get("tolerance", .001)
    frame = str(e.get("frame", after["frame"] if str(after["frame"]) in after["posed"] else ""))
    if kind == "count":
        found = [n for n in after["stored"] if matches(n, e["object"])]
        return len(found) == e["value"], f"{len(found)} objects match {e['object']}, expected {e['value']}"
    if kind == "absent":
        ok = not any(matches(n, e["object"]) for n in after["stored"])
        return ok, f"{label(name)} is {'gone' if ok else 'still there'}"
    if kind == "exists":
        ok = any(matches(n, e["object"]) for n in after["stored"])
        return ok, f"{label(name)} {'exists' if ok else 'does not exist'}"
    if kind == "setting":
        block = full(e["block"])
        e = {**e, "path": known_path(after["stored"].get(block, {}), e["path"])}
        value = after["stored"].get(block, {}).get(e["path"], "(absent)")
        named = isinstance(value, dict) and "ref" in value and e["value"] in (value["ref"], value["ref"].split(":", 1)[1])
        ok = value == e["value"] or named or type(value) in (int, float) and type(e["value"]) in (int, float) \
            and abs(value - e["value"]) <= tolerance
        return ok, f"{label(block)} {e['path']} is {show(value)}, expected {show(e['value'])}"
    if name not in after["stored"]:
        found = sorted(n for n in before["stored"] | after["stored"] if n != name and matches(n, e["object"])) \
            if "*" in name else []
        if not found:
            return False, f"{label(name)} does not exist"
        each = [expectation({**e, "object": n}, before, after) for n in found]
        wrong = [text for ok, text in each if not ok]
        return (False, f"{len(wrong)} of {len(each)} matching {e['object']} are not as expected, such as: {wrong[0]}") \
            if wrong else (True, f"all {len(each)} matching {e['object']}, such as: {each[0][1]}")
    if kind in ("follows", "independent"):
        control = full(e["control"])
        row = after["responses"].get(control, {}).get(name)
        ok = bool(row and (row[0] == "rigid" or not e.get("rigid"))) if kind == "follows" else row is None
        state = "does not move" if row is None else "moves rigidly" if row[0] == "rigid" else "moves partly"
        return ok, f"{label(name)} {state} with {label(control)}"
    if kind == "color":
        colors = object_colors(after["stored"], name)
        ok = any(all(abs(p - q) <= e.get("tolerance", .02) for p, q in zip(c[:3], e["value"])) for c in colors)
        return ok, f"{label(name)} has colours {[[round(v, 3) for v in c[:3]] for c in colors]}, " \
            f"expected {e['value']}"
    rows = after["posed"].get(frame, {})
    if name not in rows:
        return False, f"{label(name)} is not in the scene at frame {frame}"
    low, high = rows[name]["box"]
    if kind == "size":
        i = "XYZ".index(e["axis"])
        value = high[i] - low[i]
        return abs(value - e["value"]) <= tolerance, \
            f"{label(name)} measures {value:.4f} m along {e['axis']}, expected {e['value']}"
    if kind == "position":
        i, point = "XYZ".index(e["axis"]), e.get("point", "origin")
        value = {"origin": rows[name]["at"][0][i], "min": low[i], "max": high[i],
                 "center": (low[i] + high[i]) / 2}[point]
        return abs(value - e["value"]) <= tolerance, \
            f"{label(name)} has its {point} at {e['axis']} {value:.4f} m, expected {e['value']}"
    if kind == "gap":
        other = full(e["other"])
        if other not in rows:
            return False, f"{label(other)} is not in the scene"
        i = "XYZ".index(e["axis"])
        lo, hi = rows[other]["box"]
        value = max(lo[i] - high[i], low[i] - hi[i])
        return abs(value - e["value"]) <= tolerance, \
            f"The gap between {label(name)} and {label(other)} along {e['axis']} is {value:.4f} m, " \
            f"expected {e['value']}"
    was = before["posed"].get(frame, {}).get(name)
    if was is None:
        return False, f"{label(name)} was not in the original"
    centre = lambda r: [(p + q) / 2 for p, q in zip(*r["box"])]
    moved = [q - p for p, q in zip(centre(was), centre(rows[name]))]
    goal = e["by"] if kind == "moved" else [0, 0, 0]
    return math.dist(moved, goal) <= tolerance * 1.8, \
        f"{label(name)} moved by {[round(v, 4) for v in moved]} m, expected {goal}"


def known_path(facts, path):
    """Accept the usual Python spelling of a path, such as a bare custom property or quoted keys."""
    if path in facts:
        return path
    for guess in (f'["{path}"]', re.sub(r'\[(["\'])(.*?)\1\]', r"[\2]", path)):
        if guess in facts:
            return guess
    return path


def object_colors(stored, name):
    """Base colours of the principled shaders this object shows."""
    out = []
    for path, value in stored[name].items():
        if path.startswith("material_slots") and value:
            mat = stored.get(value["ref"], {})
            out += [v for p, v in mat.items() if "nodes[" in p and p.endswith("inputs[Base Color].default_value")]
    return out


def briefing(before, scope):
    """What an editor should know about the things a scope names, before touching them."""
    stored, users, lines = before["stored"], Review._users(before), []
    wanted = [c["name"] for c in scope["change"]] + scope["remove"]
    named = [n for n in stored if any(matches(n, w) for w in wanted)]
    inside = lambda n: any(matches(n, w) for w in wanted)
    shared = {full(c["name"]) for c in scope["change"] if c["shared"]}
    few = lambda names: ", ".join(map(label, sorted(names)[:5])) + (f" and {len(names) - 5} more" if len(names) > 5 else "")
    grouped = defaultdict(list)

    def say(text, who=None):
        """Lines that differ only in who they are about become one line."""
        if text not in grouped:
            lines.append(text)
        if who not in grouped[text]:
            grouped[text].append(who)

    def about(name, *aspects):
        return any(matches(name, c["name"]) and {"any", *aspects} & set(c["aspects"]) for c in scope["change"])
    for name in named:
        data = stored[name]
        refs = {r for _, r in before["links"].get(name, [])}
        for block in sorted({name, *refs, *(q for r in refs if r.startswith("mesh:") for _, q in before["links"].get(r, []))}):
            if block.startswith("object:") or block in shared:
                continue
            if block != name and not about(name, "material", *([] if block.startswith("material:") else ["geometry"])):
                continue
            others = {u for u in users(block) if not inside(u)}
            if others:
                say(f"{label(block)} is also used by {few(others)}. Changing it changes them")
        if not name.startswith("object:"):
            for other, links in before["links"].items():
                for path, target in links:
                    if target == name and ".driver." in path:
                        say(f"{{}} has a driver that reads {label(name)}", other)
            continue
        for other, links in before["links"].items():
            if other.startswith(("scene:", "collection:")) or other == name:
                continue
            for path, target in links:
                if target != name:
                    continue
                if path == "parent":
                    kind = stored[other].get("parent_type")
                    if kind not in (None, "OBJECT"):
                        say(f"{label(other)} is parented to {label(name)} by {kind.lower()} {stored[other].get('parent_bone', '')}".strip())
                elif "constraints[" in path:
                    say(f"{{}} has a constraint, {path.split('constraints[')[1].split(']')[0]}, aimed at {label(name)}", other)
                elif "modifiers[" in path:
                    say(f"{{}} has a modifier, {path.split('modifiers[')[1].split(']')[0]}, that uses {label(name)}", other)
                elif "driver" in path:
                    read = sorted({v for p, v in stored[other].items() if p.startswith(path.rsplit(".", 1)[0] + ".")
                                   and p.endswith("data_path") and v})
                    say(f"{{}} has a driver that reads {label(name)}" +
                        (f" ({', '.join(map(str, read))})" if read else ""), other)
        moves = before["responses"].get(name, {})
        if moves:
            say(f"Moving {label(name)} also moves {few(set(moves))}")
        for control, rows in before["responses"].items():
            if "|" in control and name in rows:
                owner, path = control.split("|", 1)
                say(f"{label(name)} answers to {label(owner)} {path}, which also changes {few(set(rows) - {name}) or 'nothing else'}")
        for p, v in data.items():
            if p.startswith("modifiers[") and p.endswith(("use_mirror_x", "use_axis", "].count")):
                mod = p.split("[")[1].split("]")[0]
                say(f"{{}} has a modifier, {mod}, that repeats it. Check which copies the request means", name)
        moving = sorted(p for p, v in data.items() if v == "(animated or driven)")
        if moving:
            say(f"{label(name)} has animated or driven {', '.join(moving[:4])}. A value set there is overwritten")
        if any(p.startswith("constraints[") for p in data):
            say(f"{label(name)} is held by constraints: {', '.join(sorted({p.split('[')[1].split(']')[0] for p in data if p.startswith('constraints[')}))}")
        shows = {n for n, row in before["posed"][str(before["frame"])].items() if name in row.get("copies", {}) and not inside(n)}
        if shows:
            say(f"{few(shows)} show copies of {label(name)}. Changing it changes every copy")
    return [t if None in grouped[t] else t.replace("{} has", "{} have" if len(grouped[t]) > 1 else "{} has")
            .replace("{}", few(grouped[t]), 1) for t in lines]


def review(before, after, scope):
    return Review(before, after, scope).run()
