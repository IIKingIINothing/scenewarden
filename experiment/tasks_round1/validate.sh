#!/bin/bash
# Builds good/alt/naive for every task, grades them and the unedited scene, prints a table. Exit 0 if all as required.
# usage: validate.sh [t01 t02 ...]      (results in out/<task>/, overwritten each run)
cd "$(dirname "$(readlink -f "$0")")"; export B=/opt/bl/blender R=$PWD
one(){ i=$1; k=$2; d=$R/$i; o=$R/out/$i; mkdir -p "$o"
  echo '{"notes": ["GRADER ERROR no result"]}' > "$o/$k.json"; : > "$o/$k.log"
  if [ "$k" = unedited ]; then c=$d/scene.blend; else c=$o/$k.blend
    if ! "$B" -b --factory-startup "$d/scene.blend" --python-exit-code 9 --python "$R/lib/apply.py" -- "$d/$k.py" "$c" > "$o/$k.log" 2>&1
    then echo "$i $k: edit script failed, see $o/$k.log" >&2; return; fi; fi
  "$B" -b --factory-startup --python "$d/grade.py" -- "$d/scene.blend" "$c" "$o/$k.json" >> "$o/$k.log" 2>&1; }
export -f one
T=${*:-$(ls -d t[0-9][0-9])}
for i in $T; do for k in unedited good alt naive; do echo $i $k; done; done | xargs -P4 -L1 bash -c 'one $0 $1 || true'
python3 - $T <<'P'
import json,sys
ok=True
K=('unedited','good','alt','naive')
print('%-5s %-12s %-12s %-12s %-12s %s'%('task',*K,'verdict'))
for t in sys.argv[1:]:
    r={}
    for k in K:
        j=json.load(open(f'out/{t}/{k}.json')); r[k]='ERR' if any('GRADER ERROR' in n for n in j['notes']) else '%s/%s'%(str(j['done'])[0],str(j['kept'])[0])
    v=r['unedited']=='F/T' and r['good']==r['alt']=='T/T' and r['naive'] not in('ERR','T/T')
    ok&=v
    print('%-5s %-12s %-12s %-12s %-12s %s'%(t,*[r[k] for k in K],'ok' if v else 'WRONG'))
print('(done/kept)  ALL OK' if ok else '(done/kept)  NOT OK'); sys.exit(not ok)
P
