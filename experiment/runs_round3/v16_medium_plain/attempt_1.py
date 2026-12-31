import bpy
objs=bpy.data.objects
def bay(i):
 return [objs['deck_bay' if i==1 else 'deck_bay.%03d'%(i-1)]]+[objs[f'{p}_{s}{i}'] for p in ('jpost','rail','rope') for s in 'LR']
for i in (6,7):
 for src in bay(5):
  o=src.copy()
  o.name='deck_bay.%03d'%(i-1) if src.name.startswith('deck') else src.name[:-1]+str(i)
  o.location.y+=2*(i-5)
  bpy.data.collections['Jetty'].objects.link(o)
boat=objs['rowboat_old']
for o in list(boat.children)+[boat]:
 objs.remove(o,do_unlink=True)
