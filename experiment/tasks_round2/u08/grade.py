import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
N = ['HandWinch', 'Carriage', 'WinchRail', 'WinchDrum', 'WinchCrank', 'WinchGrip']
def expect(v, o, inf): return {k: [o[k].shift((1.5, 0, 0))] for k in N}
def car(x):
    def f():
        o = bpy.data.objects['Carriage']; o.animation_data_clear(); o.location.x += x; o.update_tag()
    return f
run([V(f'frame {f}', f) for f in (1, 30, 45, 60, 75, 90, 150, 220)] + [V('carriage pulled 0.3 m', 1, car(-.3)), V('carriage pulled 0.6 m', 1, car(-.6))], expect, 35)
