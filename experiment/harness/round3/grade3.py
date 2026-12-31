import csv,json,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/user/sg')
from scenewarden.job import Job
B='/opt/bl53/blender'; S,KEY,OUT=Path(sys.argv[1]),sys.argv[2],sys.argv[3]
def grade(t,o,e,out):
    base='/srv/blind3a' if int(t[1:])<=12 else '/srv/blind3b'
    if out.exists(): out.unlink()
    p=subprocess.run([B,'-b','--factory-startup','--python',f'{base}/{t}/grade.py','--',str(o),str(e),str(out)],capture_output=True,text=True)
    if not out.exists(): return dict(done=None,kept=None,notes=['GRADER ERROR '+p.stdout[-800:]+p.stderr[-800:]])
    return json.loads(out.read_text())
def one(r):
    rid,arm,kind,rep,t=r; d=S/'runs'/rid; j=d/'.job'; job=Job(j,B); rows=job.rows
    att=[x for x in rows if x['event']=='attempt']; ok=[x for x in att if x['ok']]; cur=job.current()
    row=dict(id=rid,arm=arm,model='gpt-6.3-astra',effort=KEY,rep=rep,task=t,edits=len(att),saved=len(ok),errors=len(att)-len(ok),amends=sum(x['event']=='amend' for x in rows),edited=cur.name!='original.blend',problems=job.verify())
    if row['edited']:
        g=grade(t,j/'original.blend',cur,d/'grade.json')
        f=g if len(ok)==1 else grade(t,j/'original.blend',j/ok[0]['file'],d/'first.json')
        row['first_correct']=bool(f['done'] and f['kept'])
        row['verdicts']=[x.get('verdict') for x in rows if x['event']=='check']
        if arm!='plain': row['verdict']=job.check()['verdict']
    else: g=dict(done=False,kept=True,notes=['no edit saved']); row['first_correct']=False
    row.update(done=g['done'],kept=g['kept'],correct=bool(g['done'] and g['kept']),notes=' | '.join(g['notes'])[:3000])
    D=json.loads((d/'done.json').read_text()); row.update(seconds=D['seconds'],usage=D['usage'][0],last=(d/'last.txt').read_text().strip())
    return row
rows=[r for r in csv.reader(open(S/'runs.csv')) if r[2]=='tasks' and (S/'runs'/r[0]).exists()]
with ThreadPoolExecutor(4) as p: res=list(p.map(one,rows))
json.dump(res,open(OUT,'w'),indent=1)
for t in sorted({r['task'] for r in res}): print(t,*[f"{r['arm']}:{'OK' if r['correct'] else 'd%sk%s'%(r['done'],r['kept'])}/{r.get('verdict','-')}/{r['edits']}" for r in sorted(res,key=lambda r:r['arm']) if r['task']==t])
for r in res:
    if r['problems'] or not r['correct']: print(r['id'],r['task'],r['arm'],r.get('verdict'),r['problems'],r['notes'][:500])
