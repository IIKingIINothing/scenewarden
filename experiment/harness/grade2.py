import csv,json,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/srv/harness')
from scenegate.job import Job
from scenegate import blender
B='/opt/bl/blender'
def one(r):
    rid,arm,model,rep,t=r; d=Path('/srv/run')/rid; job=Job(d/'.job',B)
    if arm=='plain': Job_scope=None
    edits=[x for x in job.rows if x['event']=='attempt']
    cur=job.current(); out=d/'grade.json'
    row=dict(id=rid,arm=arm,model=model,rep=rep,task=t,edits=len(edits),edited=cur.name!='original.blend',intact=not job.verify())
    if row['edited']:
        if not out.exists():
            subprocess.run([B,'-b','--factory-startup','--python',f'/srv/blind2/{t}/grade.py','--',str(d/'.job/original.blend'),str(cur),str(out)],capture_output=True)
        g=json.loads(out.read_text()) if out.exists() else {'done':None,'kept':None,'notes':['GRADER ERROR none']}
        if arm!='plain':
            c=job.check(); row['verdict']=c['verdict']
    else: g={'done':False,'kept':True,'notes':['no edit saved']}
    row.update(done=g['done'],kept=g['kept'],notes=' | '.join(g['notes'])[:3000])
    return row
rows=list(csv.reader(open('/root/keep/runs2.csv')))
with ThreadPoolExecutor(4) as p: res=list(p.map(one,rows))
json.dump(res,open('/root/keep/results2.json','w'),indent=1)
for m in ('haiku','sonnet'):
    print(m)
    for t in sorted({r['task'] for r in res}):
        print(' ',t,*[f"{r['arm']}:{'OK ' if r['done'] and r['kept'] else 'd%dk%d'%(bool(r['done']),bool(r['kept']))}/{r.get('verdict','-')}/{r['edits']}" for r in res if r['task']==t and r['model']==m])
for r in res:
    if not(r['done'] and r['kept']): print(r['id'],r['task'],r['model'],r['arm'],r.get('verdict'),r['notes'][:300])
