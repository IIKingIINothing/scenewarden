"""A small MCP server over standard input and output, with no dependencies.

It offers every step except the decision. Approving or rejecting is left to a person, who uses the
command line or reads the review page.
"""
import json
import sys

from . import __version__
from .blender import BlenderError
from .cli import explain, feedback
from .job import Job, JobError, inventory
from .report import write
from .scope import ASPECTS, EXPECT, SCHEMA, ScopeError

GUIDE = f"""Edit a Blender scene safely. Order: begin, list and inspect, preview, lock, edit (repeat until it
passes), review. A scope says which objects may change and in which respects, and what must be
measurably true afterwards. Preview it first: that names hidden links and measures each expectation
now. If a locked scope turns out wrong, amend it with a reason, and the person will see that. Aspects:
{', '.join(sorted(ASPECTS))}. Expectation types: {', '.join(sorted(EXPECT))}. Metres, world axes.
An edit script is Python with bpy. It must not save or open files. If the edit cannot be done inside
the scope, say so to the person: they can start a new job."""

SCOPE = {"type": "object", "required": ["schema", "expect"], "properties": {
    "schema": {"const": SCHEMA}, "summary": {"type": "string"},
    "change": {"type": "array", "items": {"type": "object", "required": ["name", "aspects"], "properties": {
        "name": {"type": "string", "description": "object name, wildcard, or kind:name such as material:Oak"},
        "aspects": {"type": "array", "items": {"enum": sorted(ASPECTS)}},
        "shared": {"type": "boolean", "description": "true only if every user of this data should change"},
        "why": {"type": "string"}}}},
    "add": {"type": "array", "items": {"type": "object", "required": ["name"], "properties": {
        "name": {"type": "string"}, "max": {"type": "integer"}}}},
    "remove": {"type": "array", "items": {"type": "string"}},
    "expect": {"type": "array", "minItems": 1, "items": {"type": "object", "required": ["type"]},
               "description": "; ".join(f"{k}: {', '.join(sorted(n))}" + (f" (optional {', '.join(sorted(o))})"
                                        if o else "") for k, (n, o) in EXPECT.items())}}}


def _tool(name, text, needs, **fields):
    kinds = {"text": {"type": "string"}, "flag": {"type": "boolean"}, "scope": SCOPE,
             "change": {**SCOPE, "required": []}}
    return {"name": name, "description": text, "inputSchema": {
        "type": "object", "required": needs, "properties": {k: kinds[v] for k, v in fields.items()}}}


TOOLS = [
    _tool("begin", "Copy a .blend into a new job folder. The original file is never changed.",
          ["scene", "folder", "request"], scene="text", folder="text", request="text"),
    _tool("list", "List objects with their size, parent, sharing and what they move.",
          ["folder"], folder="text", pattern="text"),
    _tool("inspect", "Run Python that prints what it finds. Its changes are thrown away.",
          ["folder", "code"], folder="text", code="text", original="flag"),
    _tool("preview", "Show what depends on the parts a scope names, and measure its expectations now.",
          ["folder", "scope"], folder="text", scope="scope"),
    _tool("amend", "Widen a locked scope or replace its expectations. Recorded and shown to the person.",
          ["folder", "scope", "reason"], folder="text", scope="change", reason="text"),
    _tool("lock", "Fix the scope of the edit. This can be done once.", ["folder", "scope"],
          folder="text", scope="scope"),
    _tool("edit", "Run an edit script on the latest attempt and check the whole scene.",
          ["folder", "code"], folder="text", code="text", fresh="flag"),
    _tool("review", "Write the page a person reads before approving or rejecting.", ["folder"], folder="text"),
]


def call(name, a, blender):
    if name == "begin":
        job = Job.begin(a["scene"], a["request"], a["folder"], blender)
        count = sum(n.startswith("object:") for n in job.before["stored"])
        return f"Job ready in {job.folder} with {count} objects. {GUIDE}"
    job = Job(a["folder"], blender)
    if name == "list":
        return inventory(job.before, a.get("pattern"))
    if name == "inspect":
        ok, text = job.inspect(a["code"], a.get("original", False))
        return text if ok else f"The script stopped with an error:\n{text}"
    if name == "lock":
        return explain(*job.lock(a["scope"])) + "\nScope locked."
    if name == "preview":
        return explain(*job.preview(a["scope"]))
    if name == "amend":
        job.amend(a["scope"], a["reason"])
        return "Amended. The person will see this change and its reason."
    if name == "edit":
        row = job.edit(a["code"], a.get("fresh", False))
        if not row["ok"]:
            return f"{row['output']}\nThis attempt stopped with an error and was discarded."
        return f"{row['output']}\n{feedback(job.check())}".strip()
    if name == "review":
        return f"Ask the person to read {write(job)} and then run scenewarden approve or reject."
    raise JobError(f"There is no tool called {name}")


def answer(message, blender):
    method, params = message.get("method"), message.get("params") or {}
    if method == "initialize":
        return {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}}, "instructions": GUIDE,
                "serverInfo": {"name": "scenewarden", "version": __version__}}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "ping":
        return {}
    if method == "tools/call":
        try:
            text, bad = call(params["name"], params.get("arguments") or {}, blender), False
        except KeyError as error:
            text, bad = f"Missing argument: {error}", True
        except (JobError, ScopeError, BlenderError, OSError, TypeError, ValueError) as error:
            text, bad = str(error), True
        return {"content": [{"type": "text", "text": text or "(nothing was printed)"}], "isError": bad}
    return None


def serve(blender=None, source=None, sink=None):
    source, sink = source or sys.stdin, sink or sys.stdout
    for line in source:
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            reply = {"id": None, "error": {"code": -32700, "message": "Not valid JSON"}}
        else:
            if "id" not in message:
                continue
            result = answer(message, blender)
            reply = {"id": message["id"], "result": result} if result is not None else \
                {"id": message["id"], "error": {"code": -32601, "message": f"Unknown method {message.get('method')}"}}
        sink.write(json.dumps({"jsonrpc": "2.0", **reply}) + "\n")
        sink.flush()
