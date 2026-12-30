"""Read and validate a scope: what an edit may touch, and what must be true afterwards."""
from fnmatch import fnmatchcase
import math

SCHEMA = "scenewarden-scope/1"
ASPECTS = {"transform", "geometry", "material", "animation", "relations", "modifiers",
           "visibility", "collection", "settings", "any"}
EXPECT = {  # type: (required fields, optional fields)
    "size": ({"object", "axis", "value"}, {"tolerance", "frame"}),
    "position": ({"object", "axis", "value"}, {"point", "tolerance", "frame"}),
    "moved": ({"object", "by"}, {"tolerance", "frame"}),
    "unmoved": ({"object"}, {"tolerance", "frame"}),
    "gap": ({"object", "other", "axis", "value"}, {"tolerance", "frame"}),
    "follows": ({"object", "control"}, {"rigid"}),
    "independent": ({"object", "control"}, set()),
    "exists": ({"object"}, set()),
    "absent": ({"object"}, set()),
    "count": ({"object", "value"}, set()),
    "color": ({"object", "value"}, {"tolerance"}),
    "setting": ({"block", "path", "value"}, {"tolerance"}),
}
POINTS = {"origin", "min", "max", "center"}


class ScopeError(ValueError):
    """The scope cannot be used. The message says how to fix it."""


def full(name):
    return name if ":" in name else f"object:{name}"


def matches(name, pattern):
    """Names may hold brackets, so an exact match wins before a wildcard is tried."""
    pattern = full(pattern)
    return name == pattern or ("*" in pattern or "?" in pattern) and \
        fnmatchcase(name, pattern.replace("[", "[[]"))


def _number(v):
    return type(v) in (int, float) and math.isfinite(v)


def validate(scope, before):
    """Return a cleaned scope, or raise ScopeError listing every problem at once."""
    problems, known = [], set(before["stored"])
    if not isinstance(scope, dict) or scope.get("schema") != SCHEMA:
        raise ScopeError(f'A scope is a JSON object with "schema": "{SCHEMA}"')
    extra = set(scope) - {"schema", "summary", "change", "add", "remove", "expect"}
    if extra:
        problems.append(f"Unknown fields: {sorted(extra)}")
    clean = {"schema": SCHEMA, "summary": str(scope.get("summary", "")), "change": [], "add": [],
             "remove": [], "expect": []}
    for part in ("change", "add", "remove", "expect"):
        if not isinstance(scope.get(part, []), list):
            raise ScopeError(f"{part} must be a list")

    def exists(pattern, where):
        if not isinstance(pattern, str) or not pattern.strip() or full(pattern) in ("object:*", "*"):
            problems.append(f"{where}: name something more specific than {pattern!r}")
        elif not any(matches(k, pattern) for k in known):
            problems.append(f"{where}: nothing in the scene is called {pattern!r}")

    for i, item in enumerate(scope.get("change", []), 1):
        if not isinstance(item, dict) or not {"name", "aspects"} <= set(item) <= \
                {"name", "aspects", "shared", "why"}:
            problems.append(f"change {i}: needs name and aspects, optional shared and why")
            continue
        exists(item["name"], f"change {i}")
        bad = set(item["aspects"]) - ASPECTS if isinstance(item["aspects"], list) else {"not a list"}
        if bad or not item["aspects"]:
            problems.append(f"change {i}: aspects must come from {sorted(ASPECTS)}")
            continue
        clean["change"].append({"shared": False, "why": "", **item})
    for i, item in enumerate(scope.get("add", []), 1):
        item = {"name": item} if isinstance(item, str) else item
        if not isinstance(item, dict) or not {"name"} <= set(item) <= {"name", "max"}:
            problems.append(f"add {i}: needs name, optional max")
        else:
            clean["add"].append({"max": 50, **item})
    for i, item in enumerate(scope.get("remove", []), 1):
        exists(item, f"remove {i}")
        clean["remove"].append(item)
    for i, item in enumerate(scope.get("expect", []), 1):
        kind = item.get("type") if isinstance(item, dict) else None
        if kind not in EXPECT:
            problems.append(f"expect {i}: type must be one of {sorted(EXPECT)}")
            continue
        need, may = EXPECT[kind]
        got = set(item) - {"type"}
        if not need <= got or got - need - may:
            problems.append(f"expect {i}: {kind} needs {sorted(need)}, optional {sorted(may)}")
            continue
        if "axis" in item and item["axis"] not in ("X", "Y", "Z"):
            problems.append(f"expect {i}: axis is X, Y or Z")
        if item.get("point", "origin") not in POINTS:
            problems.append(f"expect {i}: point is one of {sorted(POINTS)}")
        if kind in ("size", "position", "gap", "count") and not _number(item["value"]):
            problems.append(f"expect {i}: value must be a number")
        if kind == "moved" and not (isinstance(item["by"], list) and len(item["by"]) == 3
                                    and all(map(_number, item["by"]))):
            problems.append(f"expect {i}: by is three numbers in metres")
        if kind == "color" and not (isinstance(item["value"], list) and len(item["value"]) == 3
                                    and all(map(_number, item["value"]))):
            problems.append(f"expect {i}: value is three linear colour numbers from 0 to 1")
        if "tolerance" in item and not (_number(item["tolerance"]) and item["tolerance"] >= 0):
            problems.append(f"expect {i}: tolerance is a number of 0 or more")
        if "frame" in item and type(item["frame"]) is not int:
            problems.append(f"expect {i}: frame is a whole number")
        clean["expect"].append(item)
    if not any(scope.get(k) for k in ("change", "add", "remove")):
        problems.append("Say what may change, be added or be removed")
    if not scope.get("expect"):
        problems.append("Give at least one expectation, so the edit can be shown to have happened")
    if problems:
        raise ScopeError("\n".join(problems))
    return clean


def merge(old, more, before):
    """A locked scope plus an amendment. Rules are only added. Expectations are replaced when given."""
    data = {**old, **{k: old[k] + more.get(k, []) for k in ("change", "add", "remove")}}
    if more.get("expect"):
        data["expect"] = more["expect"]
    data.pop("amended", None)
    return validate(data, before)


def extra_frames(scope):
    return sorted({e["frame"] for e in scope["expect"] if "frame" in e})
