import bpy
objects=bpy.data.objects
for src in ['deck_bay.004']+[p+'_'+s+'5' for p in ('jpost','rail','rope') for s in 'LR']:
    base=objects[src]
    for step in (1,2):
        obj=base.copy()
        obj.name=src[:-1]+str(int(src[-1])+step)
        obj.location.y+=2*step
        for col in base.users_collection:
            col.objects.link(obj)
boat=objects['rowboat_old']
for obj in list(boat.children)+[boat]:
    objects.remove(obj,do_unlink=True)
