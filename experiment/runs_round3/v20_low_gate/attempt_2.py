import bpy
o=bpy.data.objects
for p in ("tw_FL_", "tw_FR_"):
    base=o[p+"4"]
    brick=base.copy()
    brick.name=p+"5"
    for c in base.users_collection:
        c.objects.link(brick)
    brick.location.z=o[p+"roof"].location.z
    for k in ("roof","pole","flag"):
        o[p+k].location.z+=brick.location.z-base.location.z
r,b=o["car_red"],o["car_blue"]
r.location,b.location=b.location.copy(),r.location.copy()
o.remove(o["loose_brick"],do_unlink=True)
