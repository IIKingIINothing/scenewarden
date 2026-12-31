import bpy
objects=bpy.data.objects
for n in (6,7):
 for prefix in ['deck_bay.00']+[p+'_'+s for p in ('jpost','rail','rope') for s in 'LR']:
  deck=int(prefix.startswith('deck'))
  src=objects[prefix+str(5-deck)]
  obj=src.copy()
  obj.name=prefix+str(n-deck)
  obj.location.y+=2*(n-5)
  bpy.data.collections['Jetty'].objects.link(obj)
boat=objects['rowboat_old']
for obj in list(boat.children)+[boat]:
 objects.remove(obj,do_unlink=True)
