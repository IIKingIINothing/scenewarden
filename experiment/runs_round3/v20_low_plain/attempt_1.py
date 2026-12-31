import bpy
o=bpy.data.objects
for p in ('tw_FL_','tw_FR_'):
 top=o[p+'4']
 brick=top.copy()
 brick.name=p+'5'
 brick.location.z+=.8
 for c in top.users_collection: c.objects.link(brick)
 for part in ('roof','pole','flag'): o[p+part].location.z+=.8
r,b=o['car_red'],o['car_blue']
r.location,b.location=b.location.copy(),r.location.copy()
o.remove(o['loose_brick'],do_unlink=True)
