import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def info(v): return ['uav_body'] + [o.name for o in bpy.data.objects['uav_body'].children_recursive]
def expect(v, it, inf): return {k: [it[k].shift((0, 0, 1.5))] for k in inf}
run([V(f'frame {f}', f) for f in (1, 14, 45, 60, 68, 75, 92, 120, 150)], expect, 10, info=info)
