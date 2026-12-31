#!/bin/bash
# Builds and grades everything, 4 tasks at once. `validate.sh extra` also runs the unusual edits (x* must pass, n* must fail).
cd /srv/blind3a; T0=$SECONDS; rm -rf /srv/blind3a/out; mkdir -p out
one(){ e="unedited good alt naive"; [ "$2" = extra ] && e="$e $(ls $1 | grep -E '^[xn][0-9]+\.py' | sed 's/\.py//')"; ./check.sh $1 $e > out/$1.txt 2>&1; }
export -f one
printf '%s\n' v01 v02 v03 v04 v05 v06 v07 v08 v09 v10 v11 v12 | xargs -P4 -I{} bash -c "one {} $1"
python3 - "$1" <<'P'
import json,glob,os,sys
ok=True; print('task  edit      done   kept   verdict')
for t in [f"v{i:02}" for i in range(1,13)]:
    names=['unedited','good','alt','naive']+(sorted(os.path.basename(p)[:-3] for p in glob.glob(f'{t}/[xn][0-9]*.py')) if sys.argv[1]=='extra' else [])
    for n in names:
        try: r=json.load(open(f'out/{t}/{n}.json')); d,k=r['done'],r['kept']; bad='grader error' in str(r['notes'])
        except Exception: d=k=None; bad=True
        if n=='unedited': g=d is False and k is True
        elif n in('good','alt') or n[0]=='x': g=d is True and k is True
        else: g=not(d and k)
        g=g and not bad; ok&=g; print(f'{t}   {n:9} {d!s:6} {k!s:6} {"ok" if g else "PROBLEM"}')
print('ALL OK' if ok else 'PROBLEMS FOUND'); sys.exit(not ok)
P
R=$?; echo "$((SECONDS-T0)) s"; exit $R
