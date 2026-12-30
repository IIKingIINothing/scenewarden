import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, o, inf): return {'Bumper_B': [o['Bumper_B'].shift((0, 0, .12))]}
run([V(f'frame {f}', f) for f in (1, 60, 175)] + [V('carousel B moved', 60, shove('Carousel_B', (.5, -1, .3))), V('carousel A moved', 90, shove('Carousel_A', (.5, 1, .3)))], expect, 30)
