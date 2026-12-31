import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf):
    e = {'loose_brick': 'gone'}
    for t in ('FL', 'FR'):
        for i in range(1, 5): e[f'tw_{t}_{i}'] = [it[f'tw_{t}_{i}']]
        for p in ('roof', 'pole', 'flag'): e[f'tw_{t}_{p}'] = [it[f'tw_{t}_{p}'].shift((0, 0, .8))]
    d = Vector((9.5, -1.5, 0))
    for k in pre(it, 'car_red'): e[k] = [it[k].shift(d)]
    for k in pre(it, 'car_blue'): e[k] = [it[k].shift(-d)]
    return e
def new(v, it, inf): return {'fifth brick ' + t: [it[f'tw_{t}_4'].shift((0, 0, .8))] for t in ('FL', 'FR')}
run([V('now', 1)], expect, 14, new=new)
