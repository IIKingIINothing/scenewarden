#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-30 21:53 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_y5wqekhn7y6j1mmx5krfbyd23a · succeeded ─────────────────────────────────────────────
import json,numpy as np,pandas as pd
from scipy.stats import binomtest
p='/mnt/project-files/scenegate/analysis/'
R=pd.DataFrame(json.load(open(p+'round2.json'))); R['rep']=R.rep.astype(str)
W=R.pivot(index=['task','model','rep'],columns='arm',values='correct').astype(bool)
R['unflagged']=(~R.correct)&((R.arm=='plain')|(R.verdict=='PASS'))
U=R.pivot(index=['task','model','rep'],columns='arm',values='unflagged').astype(bool)
rng=np.random.default_rng(1)
def pair(W,name):
    a=int((W.gate&~W.plain).sum()); b=int((W.plain&~W.gate).sum())
    pv=binomtest(a,a+b).pvalue if a+b else 1
    T=W.reset_index(); g=T.assign(d=T.gate.astype(int)-T.plain.astype(int)).groupby('task').d
    s,n=g.sum().values,g.count().values; k=rng.integers(0,len(s),(20000,len(s)))
    ci=np.percentile(s[k].sum(1)/n[k].sum(1),[2.5,97.5])
    print(f'{name}: plain {W.plain.sum()}/{len(W)} gate {W.gate.sum()}/{len(W)}; gate only {a}, plain only {b}; exact McNemar p={pv:.4f}; diff {(s.sum()/n.sum()):.3f} task bootstrap 95% [{ci[0]:.3f},{ci[1]:.3f}]; tasks better {int((s>0).sum())} worse {int((s<0).sum())}')
    # task-level sign-flip (exact over tasks)
    import itertools
    nz=s[s!=0]; obs=abs(nz.sum()); 
    if len(nz): 
        t=[abs(sum(x*y for x,y in zip(nz,c))) for c in itertools.product([1,-1],repeat=len(nz))]
        print('   task-level sign flip p=',np.mean(np.array(t)>=obs))
pair(W,'correct'); 
for m in('haiku','sonnet'): pair(W.xs(m,level='model'),' correct '+m)
pair(W.drop('u02',level='task'),' correct without u02'); pair(W.drop(['u02','u11'],level='task'),' correct without u02,u11')
pair(U,'wrong and unflagged')
G=R[R.arm=='gate']
print(pd.crosstab([G.model,G.verdict],G.correct))
print('first attempt correct, gate',G.first_correct.sum(),'of',len(G)); print(pd.crosstab(G.first_correct,G.correct))
print('gate runs failing at least once',sum('FAIL' in v for v in G.verdicts), 'of which first attempt right', sum(('FAIL' in v) and f for v,f in zip(G.verdicts,G.first_correct)))
print(R.groupby(['model','arm'])[['tokens','seconds','saved']].agg(['median','mean']).round(0).to_string())
q=json.load(open(p+'round1.json')); Q=pd.DataFrame(q); Q['correct']=(Q.done.fillna(False).astype(bool)&Q.kept.fillna(False).astype(bool)); Q=Q[Q.arm!='scoped']
pair(Q.pivot(index=['task','model'],columns='arm',values='correct'),'round 1 correct')

# ── cell 2 · run_tfsng6xshag89k6r9v7gn0zfyv · succeeded ─────────────────────────────────────────────
import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib.pyplot as plt
def cat(r):
    if not r.get('edited',True): return 'No edit made'
    ok=r['correct']
    if r['arm']=='plain' or r['verdict']=='PASS': return 'Right, delivered' if ok else 'Wrong, no warning'
    if r['verdict']=='REVIEW': return 'Right, flagged for review' if ok else 'Wrong, flagged for review'
    return 'Right, blocked' if ok else 'Wrong, blocked'
C1=Q.apply(cat,axis=1).groupby(Q.arm).value_counts().unstack(fill_value=0); C2=R.apply(cat,axis=1).groupby(R.arm).value_counts().unstack(fill_value=0)
print(C1.to_string()); print(C2.to_string())
apply_figure_style(sizes=(10,9,9))
style={'Right, delivered':('#1f5f99','','w'),'Right, flagged for review':('#8fbbe0','','k'),'Right, blocked':('#ffffff','///','k'),
 'No edit made':('#d9d9d9','','k'),'Wrong, flagged for review':('#f3c08a','','k'),'Wrong, no warning':('#b5460f','xx','w')}
fig,axs=plt.subplots(2,1,figsize=(7,3.9),sharex=True,layout='constrained')
for ax,C,t in((axs[0],C1,'Round 1, version 0.1: 24 edits per row'),(axs[1],C2,'Round 2, version 0.2, new tasks: 36 edits per row')):
    for y,arm in((1,'plain'),(0,'gate')):
        x=0; n=C.loc[arm].sum()
        for k,(c,h,tc) in style.items():
            v=C.loc[arm].get(k,0)
            if not v: continue
            w=100*v/n; ax.barh(y,w,left=x,color=c,hatch=h,edgecolor='#333333',lw=.6,height=.62)
            ax.text(x+w/2,y,str(v),ha='center',va='center',color='k',fontsize=9,bbox=dict(fc='w',ec='none',pad=1.2,alpha=.95)); x+=w
    ax.set_yticks([1,0],['AI alone','AI with the checker']); ax.set_title(t,loc='left'); ax.set_xlim(0,101); ax.set_ylim(-.5,1.5)
axs[1].set_xlabel('Share of edits (%); numbers are counts')
from matplotlib.patches import Patch
fig.legend(handles=[Patch(fc=c,hatch=h,ec='#333333',lw=.6,label=k) for k,(c,h,_) in style.items()],loc='outside lower center',ncols=3)
# Shows: Outcomes with and without the checker: stacked bars, share of edits across, AI alone and AI with checker down, two rounds. In round 2 wrong edits with no warning fell from 10 of 36 to 1 of 36.
# Methods:
# 1. Each edit was made by a Claude agent and scored right or wrong by a hidden script written by a separate Claude session.
# 2. Edits by the checker group were sorted by the checker's verdict: passed, flagged for a person, or blocked.
# 3. Counts from Haiku and Sonnet runs were pooled within each round; round 1's third group is left out.
fig.savefig('outcomes.png'); check_figure(fig,'outcomes.png',final_width_in=7,min_pt=8); plt.close(fig)

