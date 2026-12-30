"""The page a person reads before approving or rejecting an edit."""
from html import escape
import json

from . import blender, scope as scopes
from .job import JobError

STYLE = """
:root{--ink:#1d2320;--soft:#5d6863;--line:#d9ddd8;--paper:#f6f7f4;--card:#fff;--bad:#a33a1f;--good:#23694a}
@media(prefers-color-scheme:dark){:root{--ink:#e8ece8;--soft:#9aa6a0;--line:#343b37;--paper:#171b19;--card:#1f2522;--bad:#ef8f73;--good:#7fcfa6}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,sans-serif}
main{max-width:980px;margin:auto;padding:40px 20px 80px}h1{font-size:28px;line-height:1.25;margin:0 0 8px;text-wrap:balance}
h2{font-size:18px;margin:36px 0 10px}.soft{color:var(--soft)}.verdict{font-weight:650}.FAIL{color:var(--bad)}.PASS{color:var(--good)}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;margin:12px 0}figure{margin:0}
img{width:100%;display:block;border-radius:6px;border:1px solid var(--line)}figcaption{font-size:14px;color:var(--soft);padding:4px 0}
ul{padding-left:20px;margin:8px 0}li{margin:4px 0;overflow-wrap:anywhere}pre{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px;overflow:auto;font-size:13px}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{text-align:left;padding:7px 10px 7px 0;border-top:1px solid var(--line);vertical-align:top}
"""


def write(job, pictures=True):
    current = job.current()
    if current.name == "original.blend":
        raise JobError("There is no edit to review yet")
    result, scope = job.check(), job.scope
    shown = ""
    if pictures:
        names = {f["name"].split(":", 1)[1] for f in result["findings"] if f["name"].startswith("object:")}
        before = [n for n in job.before["stored"] if n.startswith("object:")]
        for rule in [*(c["name"] for c in scope["change"]), *scope["remove"]]:
            names.update(n.split(":", 1)[1] for n in before if scopes.matches(n, rule))
        view = job.folder / "view.json"
        view.unlink(missing_ok=True)
        for source, tag in ((job.folder / "original.blend", "before"), (current, "after")):
            code, text = blender.run(job.blender, source, blender.HERE / "picture.py",
                                     [job.folder, tag, json.dumps(sorted(names)), view],
                                     trust=job.info["trust"])
            if code:
                shown = f"<p>Pictures could not be made: {escape(blender.tail(text, 3))}</p>"
        for name, title in (("scene", "Scene camera"), ("close", "Around the edited parts")):
            if all((job.folder / f"{t}_{name}.jpg").exists() for t in ("before", "after")):
                shown += '<div class="pair">' + "".join(
                    f'<figure><img src="{t}_{name}.jpg" alt="{title}, {t}"><figcaption>{title}, {t}'
                    "</figcaption></figure>" for t in ("before", "after")) + "</div>"

    def items(rows):
        return "<ul>" + "".join(f"<li>{escape(r)}</li>" for r in rows) + "</ul>" if rows else "<p>None.</p>"
    pick = lambda test: [f["text"] for f in result["findings"] if test(f)]
    later = pick(lambda f: f["kind"] in ("relation", "later"))
    bad, notes = pick(lambda f: f["violation"]), pick(lambda f: f["kind"] == "note")
    now = pick(lambda f: f["violation"] and f["kind"] != "relation")
    allowed = [f"{c['name']}: {', '.join(c['aspects'])}" + (" for every object that shares it" if c["shared"] else "")
               + (f". {c['why']}" if c["why"] else "") for c in scope["change"]]
    allowed += [f"{a['name']}: may be added" for a in scope["add"]] + [f"{r}: may be removed" for r in scope["remove"]]
    checks = {r["file"]: r for r in job.rows if r["event"] == "check"}
    tries = "".join(
        f"<tr><td>{r['number']}</td><td>{escape(r['source'])}</td><td>" +
        (f"{checks[r['file']]['violations']} problems" if r["ok"] and r["file"] in checks else
         "not checked" if r["ok"] else "stopped with an error") +
        f"</td><td><a href=\"{r['script']}\">script</a></td></tr>" for r in job.rows if r["event"] == "attempt")
    done = job.last("approve", "reject")
    amended = [f"{r['reason']} ({json.dumps(r['added'])[:300]})" for r in job.rows if r["event"] == "amend"]
    verdict = "The edit passes, after the AI changed its own scope. Read the changes below" \
        if result["verdict"] == "REVIEW" else "The edit stayed inside its scope and did what it promised" if result["verdict"] == "PASS" \
        else f"{len(bad)} problems. Approving this overrides the checker"
    page = f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{escape(job.info['request'][:70])}</title><style>{STYLE}</style><main>
<h1>{escape(job.info['request'])}</h1>
<p class="verdict {result['verdict']}">{verdict}</p>
{f'<p>Decision: {done["event"]} by {escape(done["by"])}. {escape(done["reason"])}</p>' if done else ''}
{f'<p class="FAIL">{escape(result["warning"])}</p>' if result.get("warning") else ''}
{shown}
<h2>Wrong in the scene now</h2>{items(now)}
<h2>Would break when the scene is used</h2><p class="soft">Found by nudging every part that others depend on, before and after the edit.</p>{items(later)}
<h2>What was promised, as measured</h2>{items([('Met: ' if c['ok'] else 'Not met: ') + c['text'] for c in result['expectations']])}
<h2>What the edit was allowed to touch</h2><p class="soft">The AI wrote this before editing. Check that it matches the request.</p>{items(allowed)}
{'<h2>Changes the AI made to its scope</h2>' + items(amended) if amended else ''}
<h2>Expected consequences and notes</h2>{items(notes[:40])}
<h2>Attempts</h2><table><tr><th>No.</th><th>Started from</th><th>Result</th><th></th></tr>{tries}</table>
<h2>The accepted script</h2><pre>{escape(current.with_suffix('.py').read_text(encoding='utf8'))}</pre>
<p class="soft">Original {job.info['sha256'][:16]}, Blender {escape(job.info['blender'])}, SceneWarden {job.info['version']}.</p>
</main></html>"""
    path = job.folder / "review.html"
    path.write_text(page, encoding="utf8")
    return path
