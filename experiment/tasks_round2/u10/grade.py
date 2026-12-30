import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glib import *
def expect(v, o, inf):
    ks = [k for k in o if k.split('>')[0].startswith('Van') or k == 'DeliveryVan']; R = Matrix.Rotation(math.pi, 4, 'Z')
    P = [Vector((*inf[:2], 0))]; w = pool([o[k] for k in ks]); P.append(Vector((*((w.lo + w.hi) / 2)[:2], 0)))
    return {k: [o[k].moved(Matrix.Translation(p) @ R @ Matrix.Translation(-p)) for p in P] for k in ks}
run([V('as is', 1), V('van driven off', 1, shove('DeliveryVan', (0, -1, 0)))], expect, 30, info=lambda v: tuple(bpy.data.objects['DeliveryVan'].matrix_world.translation))
