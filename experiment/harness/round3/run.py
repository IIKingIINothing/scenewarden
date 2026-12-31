"""run.py MODEL EFFORT WORKERS [ID...] : run Codex once in every folder that has not run yet, in a fixed shuffled order."""
import csv,json,os,random,shutil,subprocess,sys,threading,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent; model,effort,workers,*ids=sys.argv[1:]
rows=[r for r in csv.reader(open(H/'runs.csv')) if (r[0] in ids if ids else r[2]=='tasks')]
random.Random(3).shuffle(rows); lock=threading.Lock()
PROMPT='Read TASK.md in this folder and do exactly what it says, working only in this folder. Your final reply is the single word the task asks for.'
def one(r):
    d=H/'runs'/r[0]
    if (d/'done.json').exists(): return
    if (H/'STOP').exists(): return
    cmd=[shutil.which('codex'),'exec','--ignore-user-config','--ignore-rules','--skip-git-repo-check','--sandbox','workspace-write','-c','windows.sandbox=elevated',
         '-c',f'model={model}','-c',f'model_reasoning_effort={effort}','--json','-C',str(d),'-o',str(d/'last.txt'),PROMPT]
    t=time.time(); late=False
    with open(d/'events.jsonl','w',encoding='utf8') as o, open(d/'stderr.txt','w',encoding='utf8') as e:
        p=subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=o,stderr=e,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0))
        try: code=p.wait(1800)
        except subprocess.TimeoutExpired:
            late=True; code=None
            if os.name=='nt': subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True)
            else: p.kill()
    usage=[json.loads(l).get('usage') for l in open(d/'events.jsonl',encoding='utf8',errors='replace') if '"usage"' in l]
    led=[json.loads(l) for l in open(d/'.job'/'ledger.jsonl',encoding='utf8')]
    out=dict(id=r[0],model=model,effort=effort,seconds=round(time.time()-t),code=code,late=late,usage=usage[-1:] ,edits=sum(x['event']=='attempt' for x in led))
    # a run that never reached the model is not a result: leave it without done.json so it can be repeated
    if usage or late: (d/'done.json').write_text(json.dumps(out))
    with lock: print(time.strftime('%H:%M'),out if (usage or late) else ('NOT COUNTED',out),flush=True)
with ThreadPoolExecutor(int(workers)) as p: list(p.map(one,rows))
