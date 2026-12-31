import json,re,collections,sys,statistics as st
from pathlib import Path
R=json.load(open(sys.argv[2])); S=Path(sys.argv[1]); ids={r['id'] for r in R}|{p.name for p in Path('/srv/r3x/runs').iterdir()}
for r in R:
    if not r['first_correct'] or r['edits']>1 or r['amends'] or r.get('verdict','PASS')!='PASS': print({k:r.get(k) for k in('id','task','arm','edits','errors','amends','verdicts','verdict','first_correct','correct','seconds')})
for a in('plain','gate'):
    X=[r for r in R if r['arm']==a]; print(a,'sec',st.median(r['seconds'] for r in X),'in',st.median(r['usage']['input_tokens'] for r in X),'out',st.median(r['usage']['output_tokens'] for r in X))
hit=collections.defaultdict(set)
for r in R:
    d=S/'runs'/r['id']; s=[]
    for l in open(d/'session.jsonl',encoding='utf8',errors='replace'):
        p=json.loads(l).get('payload') or {}
        if 'call' in str(p.get('type')) and 'output' not in str(p.get('type')): s.append(json.dumps(p))
    for l in open(d/'events.jsonl',encoding='utf8',errors='replace'):
        i=json.loads(l).get('item',{})
        if i.get('type')!='agent_message': s.append(i.get('command','')+json.dumps(i.get('changes','')))
        if re.search('denied|refused|blocked by policy',i.get('aggregated_output','') or '',re.I): hit[r['id']].add('DENIED?')
    for x in s:
        for i in ids-{r['id']}:
            if i in x: hit[r['id']].add('other '+i)
        for m in re.findall(r'\.codex|\.\.[\\/]|r3\\+tasks|grade|blind|runs\.csv|https?://|[A-Z]:\\+[^\s"\']{0,90}',x):
            if r['id'] not in m and 'powershell.exe' not in m: hit[r['id']].add(m)
print('path hits',dict(hit))
