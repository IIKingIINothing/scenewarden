import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf):
    e = {k: 'gone' for k in pre(it, 'pot_empty')}
    for k in pre(it, 'post.'):   # stretched in one piece, or with a piece spliced on top (inner end faces remain)
        p = it[k]; e[k] = [zmap(p, lambda z: .05 + (z - .05) * 2.75 / 2.35), mpool([p, zmap(p, lambda z: 2.4 + (z - .05) * .4 / 2.35)])]
    e.update({k: [it[k].shift((0, 0, .4))] for k in pre(it, 'beam_', 'rafter', 'lantern_')}); return e
run([V('now', 1)], expect, 10)
