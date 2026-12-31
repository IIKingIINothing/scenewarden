"""copy_sessions.py [ID...] : copy each run's own Codex session file to runs/ID/session.jsonl. With no ID, all counted runs.
Finds the file by name from the thread id in events.jsonl. Opens no other session file and leaves originals alone."""
import csv, hashlib, json, shutil, sys
from pathlib import Path

H = Path(__file__).resolve().parent
S = Path.home() / '.codex' / 'sessions'
ids = sys.argv[1:] or [r[0] for r in csv.reader(open(H / 'runs.csv')) if r[2] == 'tasks']
names = {}
for p in S.rglob('*.jsonl'):
    names.setdefault(p.stem[-36:], []).append(p)
done, bad, unrun = 0, [], 0
for i in ids:
    d = H / 'runs' / i
    if not (d / 'events.jsonl').exists():
        unrun += 1
        continue
    threads = [json.loads(l)['thread_id'] for l in open(d / 'events.jsonl', encoding='utf8', errors='replace')
               if l.startswith('{"type":"thread.started"')]
    found = names.get(threads[0], []) if len(threads) == 1 else []
    if len(found) != 1:
        bad.append((i, f'{len(threads)} threads, {len(found)} session files'))
        continue
    out = d / 'session.jsonl'
    shutil.copyfile(found[0], out)
    same = hashlib.sha256(found[0].read_bytes()).digest() == hashlib.sha256(out.read_bytes()).digest()
    if same:
        done += 1
    else:
        bad.append((i, 'copy differs'))
print(f'copied {done}, not run {unrun}, problems {bad}')
