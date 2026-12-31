#!/bin/bash
# check.sh TASK SCRIPT... : grade arbitrary edits. Prints result per script.
B="/opt/bl53/blender -b --factory-startup"; R=/srv/blind3a; W=$R/out/$1; mkdir -p $W; t=$1; shift
[ -n "$NOBUILD" ] || $B --python-exit-code 9 --python $R/$t/build.py -- $W/scene.blend > $W/build.log 2>&1 || { echo "$t BUILD FAIL"; tail -15 $W/build.log; exit 1; }
[ -n "$V" ] && grep BUILT $W/build.log
for s in "$@"; do
  c=$W/scene.blend
  if [ $s != unedited ]; then c=$W/$s.blend; rm -f $c; $B $W/scene.blend --python-exit-code 9 --python $R/$t/$s.py --python-expr "import bpy;bpy.ops.wm.save_as_mainfile(filepath='$c',copy=True)" > $W/$s.log 2>&1 || { echo "$t $s EDIT FAIL"; tail -8 $W/$s.log; }; fi
  $B --python $R/$t/grade.py -- $W/scene.blend $c $W/$s.json > $W/$s.grade.log 2>&1
  python3 - $t $s $W/$s.json $V <<'P'
import json,sys
t,s,f=sys.argv[1:4]
try: r=json.load(open(f))
except Exception as e: print(t,s,'NO RESULT'); sys.exit()
print(f"{t} {s:10} done={r['done']!s:5} kept={r['kept']!s:5}"); 
if len(sys.argv)>4: print('    '+'\n    '.join(n[-300:] for n in r['notes'][:8]))
P
done
