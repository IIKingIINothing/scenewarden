import json,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
B='/opt/bl/blender'; R=json.load(open('/root/keep/results2.json'))
def one(r):
    d=Path('/srv/run')/r['id']/'.job'; rows=[json.loads(l) for l in open(d/'ledger.jsonl')]
    ok=[x for x in rows if x['event']=='attempt' and x['ok']]
    r['saved']=len(ok); r['errors']=sum(x['event']=='attempt' and not x['ok'] for x in rows)
    r['amends']=sum(x['event']=='amend' for x in rows)
    r['correct']=bool(r['done'] and r['kept'])
    if len(ok)==1: r['first_correct']=r['correct']
    else:
        out=d.parent/'first.json'
        subprocess.run([B,'-b','--factory-startup','--python',f'/srv/blind2/{r["task"]}/grade.py','--',str(d/'original.blend'),str(d/ok[0]['file']),str(out)],capture_output=True)
        g=json.loads(out.read_text()); r['first_correct']=bool(g['done'] and g['kept'])
    r['verdicts']=[x.get('verdict') for x in rows if x['event']=='check']
    return r
with ThreadPoolExecutor(4) as p: R=list(p.map(one,R))
json.dump(R,open('/root/keep/results2.json','w'),indent=1)
