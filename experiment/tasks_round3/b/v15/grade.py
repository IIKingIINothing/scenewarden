import sys; sys.path.insert(0, '/srv/blind3b')
from glib import *
def expect(v, it, inf):
    e = {k: 'gone' for k in it if k.startswith('border_') and '>lavender#' in k}; assert len(e) > 15, len(e); return e
run([V('now', 1)], expect, 1, tol=.004)
