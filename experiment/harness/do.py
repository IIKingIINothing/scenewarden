import json,sys,shutil
from pathlib import Path
sys.path.insert(0,'/srv/harness'); sys.dont_write_bytecode=True
from scenegate import blender
from scenegate.job import Job,JobError,inventory
from scenegate.scope import ScopeError
from scenegate.cli import feedback, explain
B='/opt/bl/blender'
here=Path(sys.argv[1]); arm=(here/'.arm').read_text(); cmd=sys.argv[2]; a=sys.argv[3:]
allowed={'plain':['look','edit'],'scoped':['list','look','lock','edit'],'gate':['list','look','preview','lock','amend','edit']}[arm]
if cmd not in allowed: sys.exit(f'Commands: {", ".join(allowed)}')
job=Job(here/'.job',B)
if arm=='plain':  # this arm has no scope step, so it must not be asked for one
    Job.scope=property(lambda self: {'plain': True})
try:
    if cmd=='list': print(inventory(job.before,a[0] if a else None))
    elif cmd=='look':
        ok,t=job.inspect(Path(a[0]).read_text(),'--original' in a); print(t)
    elif cmd=='preview': print(explain(*job.preview(json.loads(Path(a[0]).read_text()))))
    elif cmd=='lock': print(explain(*job.lock(json.loads(Path(a[0]).read_text())))); print('Scope locked.')
    elif cmd=='amend': job.amend(json.loads(Path(a[0]).read_text()),' '.join(a[1:])); print(feedback(job.check()) if job.last('attempt') else 'Amended.')
    else:
        r=job.edit(Path(a[0]).read_text(),'--fresh' in a); print(r['output'])
        left=5-r['number']
        if not r['ok']: print('This attempt stopped with an error and was discarded.')
        elif arm=='gate': print(feedback(job.check()))
        else: print('Saved.')
        print(f'{left} attempts left.')
except (JobError,ScopeError,blender.BlenderError,OSError,ValueError,IndexError) as e: sys.exit(f'ERROR {e}')
