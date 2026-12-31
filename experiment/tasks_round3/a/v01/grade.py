import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): 
    n = [o.name for o in bpy.data.collections['Line B'].objects]
    return n + [o.name for o in bpy.data.objects if any(c.type == 'FOLLOW_PATH' and c.target and c.target.name == 'NurbsPath.004' for c in o.constraints)]
def expect(v, it, inf): return {k: [it[k].shift((0, 1.5, 0))] for k in inf if k in it}
run([V(f'frame {f}', f) for f in (1, 35, 60, 90, 125)], expect, 10, info=info)
