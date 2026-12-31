import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H)); sys.dont_write_bytecode=True
for f in (sys.stdout,sys.stderr): f.reconfigure(encoding='utf8',errors='replace')
from scenewarden import blender
from scenewarden.job import Job,JobError,inventory
from scenewarden.scope import ScopeError
from scenewarden.cli import feedback, explain
B=(H/'blender.txt').read_text(encoding='utf8').strip()
here=Path(sys.argv[1]).resolve(); arm=(here/'.arm').read_text(encoding='utf8'); cmd=sys.argv[2]; a=sys.argv[3:]
allowed={'plain':['look','edit'],'scoped':['list','look','lock','edit'],'gate':['list','look','preview','lock','amend','edit']}[arm]
if cmd not in allowed: sys.exit(f'Commands: {", ".join(allowed)}')
job=Job(here/'.job',B)
if arm=='plain':  # this arm has no scope step, so it must not be asked for one
    Job.scope=property(lambda self: {'plain': True})
try:
    if cmd=='list': print(inventory(job.before,a[0] if a else None))
    elif cmd=='look':
        ok,t=job.inspect(Path(a[0]).read_text(encoding='utf8'),'--original' in a); print(t)
    elif cmd=='preview': print(explain(*job.preview(json.loads(Path(a[0]).read_text(encoding='utf8')))))
    elif cmd=='lock': print(explain(*job.lock(json.loads(Path(a[0]).read_text(encoding='utf8'))))); print('Scope locked.')
    elif cmd=='amend': job.amend(json.loads(Path(a[0]).read_text(encoding='utf8')),' '.join(a[1:])); print(feedback(job.check()) if job.last('attempt') else 'Amended.')
    else:
        r=job.edit(Path(a[0]).read_text(encoding='utf8'),'--fresh' in a); print(r['output'])
        left=5-r['number']
        if not r['ok']: print('This attempt stopped with an error and was discarded.')
        elif arm=='gate': print(feedback(job.check()))
        else: print('Saved.')
        print(f'{left} attempts left.')
except (JobError,ScopeError,blender.BlenderError,OSError,ValueError,IndexError) as e: sys.exit(f'ERROR {e}')
