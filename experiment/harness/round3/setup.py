"""setup.py KIND ARM REP TASK... : make run folders. KIND is tasks or dev."""
import hashlib,json,shutil,sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H)); sys.dont_write_bytecode=True
from scenewarden.job import Job
kind,arm,rep,*tasks=sys.argv[1:]
B=(H/'blender.txt').read_text().strip()
COMMON='''# Task
Edit the Blender scene in this folder as the request asks. Request:

> {req}

Change what the request asks for and nothing else. Everything unrelated must stay as it is, and everything that worked in the scene must still work afterwards.

Work only inside this folder and only through `.\\do`. Do not open other folders, start Blender yourself, use the network, message anyone, or start other agents. Use only the shell and your file tools. Nobody can answer questions.

- `.\\do look FILE.py` runs your Python (with `bpy`) on the latest saved version, prints what you print, and throws changes away. Add `--original` to look at the original. Use it as often as you like.
- `.\\do edit FILE.py` runs your Python on the latest saved version and saves the result. Add `--fresh` to start again from the original. You have at most 5 edits. Do not save or open files in the script. An edit that stops with an error is discarded.
'''
SCOPE='''- `.\\do list ["Name*"]` lists objects with size, position, parent, shared data and what moves with them.
- `.\\do preview SCOPE.json` names what depends on the parts in a scope and measures each expectation on the original. Read it, then correct the scope and preview again until it says what you mean.
- `.\\do lock SCOPE.json` must come before the first edit and can be done once. It states which objects the edit may touch and what must be measurably true afterwards.
- `.\\do amend MORE.json "reason"` adds to a locked scope, or replaces its expectations. Only for something the request truly requires, because a person will see it.

Scope format:
```json
{"schema": "scenewarden-scope/1",
 "change": [{"name": "Hinged door", "aspects": ["geometry"]}],
 "add": [{"name": "Door pull*", "max": 2}],
 "remove": ["Old pull"],
 "expect": [{"type": "size", "object": "Hinged door", "axis": "X", "value": 0.625, "tolerance": 0.001}]}
```
Names are objects (`*` is a wildcard) or `kind:name`, such as `material:Oak`. List each object the request asks to change, and any whose settings must change to do that. Do not list the whole scene. Aspects: transform, geometry, material, animation, relations (parents and constraints), modifiers, visibility, collection, settings, any. Set `"shared": true` on a mesh or material entry only when every user of it should change.

Expectations, in metres and world axes, optional `tolerance` and `frame` where a measurement is involved: `size` (object, axis, value), `position` (object, axis, value, optional point: origin, min, max or center), `moved` (object, by: [x, y, z]), `unmoved` (object), `gap` (object, other, axis, value), `follows` and `independent` (object, control), `exists` and `absent` (object), `count` (object pattern, value), `color` (object, value: [r, g, b] linear), `setting` (block, path, value).
'''
GATE='''
After each edit the whole scene is compared with the original. The tool reports anything outside your scope, links that no longer work, and expectations that are not met. Repair the edit until it says PASS. If a complaint is about something the request truly requires, or about an expectation you wrote wrongly, amend the scope: the edit then says REVIEW, which is also fine. If you cannot reach either, leave your best version as the last edit and it will be held for a person.
'''
END='''
When you have finished, reply with exactly one word: DONE or HELD.
'''
for t in tasks:
    rid=hashlib.sha256(f'{arm}{rep}{t}round3'.encode()).hexdigest()[:8]
    d=H/'runs'/rid; d.mkdir(parents=True)
    req=(H/kind/t/'request.txt').read_text(encoding='utf8').strip()
    Job.begin(str(H/kind/t/'scene.blend'),req,d/'.job',B)
    (d/'.arm').write_text(arm)
    if sys.platform=='win32': (d/'do.cmd').write_text(f'@"{sys.executable}" "{H/"do.py"}" "%~dp0." %*\n')
    else: (d/'do').write_text(f'#!/bin/sh\nexec python3 {H}/do.py {d} "$@"\n'); (d/'do').chmod(0o755)
    (d/'TASK.md').write_text(COMMON.format(req=req)+(SCOPE+GATE if arm=='gate' else '')+END,encoding='utf8')
    with open(H/'runs.csv','a') as f: f.write(f'{rid},{arm},{kind},{rep},{t}\n')
    print(rid,arm,t,flush=True)
