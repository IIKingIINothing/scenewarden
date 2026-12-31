#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-31 04:48 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_v4sx4d3d4pwhw7fm3v1ht7ry12 · succeeded ─────────────────────────────────────────────
import json,os,numpy as np,pandas as pd
from scipy.stats import binomtest,wilcoxon
p='/mnt/project-files/scenegate/analysis/'
print(os.stat(p+'round3.json').st_size)
D=pd.DataFrame(json.load(open(p+'round3.json')))
for eff,X in D.groupby('effort'):
    print('==',eff)
    W=X.pivot(index='task',columns='arm',values='correct').astype(bool)
    a=int((W.gate&~W.plain).sum()); b=int((W.plain&~W.gate).sum())
    print('right plain',W.plain.sum(),'gate',W.gate.sum(),'of',len(W),'discordant',a,b,'McNemar p',binomtest(a,a+b).pvalue if a+b else 1.0)
    print('by trap',X.groupby(['trap','arm']).correct.agg(['sum','size']).to_string())
    for arm in('plain','gate'):
        k=int((~X[X.arm==arm].correct).sum()); ci=binomtest(k,24).proportion_ci(.95,'exact'); print(arm,'wrong',k,'/24 exact 95% CI',round(ci.low,3),round(ci.high,3))
    G=X[X.arm=='gate']; print('verdicts',G.verdict.value_counts().to_dict(),'first right gate',G.first_correct.sum(),'plain',X[X.arm=='plain'].first_correct.sum())
    print('gate runs with a FAIL on a right first edit',sum(('FAIL' in v) and f for v,f in zip(G.verdicts,G.first_correct)), 'on a wrong one',sum(('FAIL' in v) and not f for v,f in zip(G.verdicts,G.first_correct)))
    S=X.pivot(index='task',columns='arm',values='seconds'); K=X.pivot(index='task',columns='arm',values='tokens')
    rng=np.random.default_rng(3); i=rng.integers(0,24,(20000,24))
    for n,T in(('seconds',S),('tokens',K)):
        d=(T.gate-T.plain).values; print(n,'median',T.plain.median(),T.gate.median(),'median paired diff',np.median(d),'boot 95%',np.percentile(np.median(d[i],1),[2.5,97.5]),'wilcoxon p',round(wilcoxon(d).pvalue,4))
print('tasks with a wrong final edit in any run',D[~D.correct].task.nunique())

# ── cell 2 · run_6y8jg8wzpeeb81qdxvzy2p2ng4 · succeeded ─────────────────────────────────────────────
import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
R=pd.DataFrame(json.load(open(p+'round2.json')))
Q=pd.DataFrame(json.load(open(p+'round1.json'))); Q['correct']=(Q.done.fillna(False).astype(bool)&Q.kept.fillna(False).astype(bool)); Q=Q[Q.arm!='scoped']
def cat(r):
    if not r.get('edited',True): return 'No edit made'
    ok=r['correct']
    if r['arm']=='plain' or r['verdict']=='PASS': return 'Right, delivered' if ok else 'Wrong, no warning'
    if r['verdict']=='REVIEW': return 'Right, flagged for review' if ok else 'Wrong, flagged for review'
    return 'Right, blocked' if ok else 'Wrong, blocked'
C=lambda X: X.apply(cat,axis=1).groupby(X.arm).value_counts().unstack(fill_value=0)
P=[(C(Q),'Round 1, version 0.1, Claude: 24 edits per row'),(C(R),'Round 2, version 0.2, new tasks, Claude: 36 edits per row'),
   (C(D[D.effort=='medium']),'Round 3, version 0.2, new tasks, Codex at medium effort: 24 edits per row'),(C(D[D.effort=='low']),'Round 3, same tasks, Codex at low effort: 24 edits per row')]
for c,t in P: print(t); print(c.to_string())
apply_figure_style(sizes=(10,9,9))
style={'Right, delivered':('#1f5f99',''),'Right, flagged for review':('#8fbbe0',''),'Right, blocked':('#ffffff','///'),
 'No edit made':('#d9d9d9',''),'Wrong, flagged for review':('#f3c08a',''),'Wrong, no warning':('#b5460f','xx')}
fig,axs=plt.subplots(4,1,figsize=(7,6.6),sharex=True,layout='constrained')
for ax,(c,t) in zip(axs,P):
    for y,arm in((1,'plain'),(0,'gate')):
        x=0; n=c.loc[arm].sum()
        for k,(col,h) in style.items():
            v=c.loc[arm].get(k,0)
            if not v: continue
            w=100*v/n; ax.barh(y,w,left=x,color=col,hatch=h,edgecolor='#333333',lw=.6,height=.62)
            ax.text(x+w/2,y,str(v),ha='center',va='center',color='k',fontsize=9,bbox=dict(fc='w',ec='none',pad=1.2,alpha=.95)); x+=w
    ax.set_yticks([1,0],['AI alone','AI with the checker']); ax.set_title(t,loc='left'); ax.set_xlim(0,101); ax.set_ylim(-.5,1.5)
axs[-1].set_xlabel('Share of edits (%); numbers are counts')
fig.legend(handles=[Patch(fc=c,hatch=h,ec='#333333',lw=.6,label=k) for k,(c,h) in style.items()],loc='outside lower center',ncols=3)
# Shows: Outcomes with and without the checker: stacked bars, share of edits across, AI alone and AI with checker down, four panels. In round 3 Codex made no wrong final edit in either group.
# Changed: round 3 added as two panels, one for each Codex effort level.
# Methods:
# 1. Each edit was made by an AI agent and scored right or wrong by a hidden script written by a separate Claude session.
# 2. Edits by the checker group were sorted by the checker's verdict: passed, flagged for a person, or blocked.
# 3. Rounds 1 and 2 pool Claude models within a round; round 1's third group is left out.
# 4. Round 3 uses Codex on the same tasks at two effort levels, drawn separately.
fig.savefig('outcomes.png'); check_figure(fig,'outcomes.png',final_width_in=7,min_pt=8); plt.close(fig)

