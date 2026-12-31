import bpy
objects = bpy.data.objects
for prefix in ('tw_FL_', 'tw_FR_'):
    top = objects[prefix+'4']
    brick = top.copy()
    brick.name = prefix+'5'
    brick.location.z = objects[prefix+'roof'].location.z
    for collection in top.users_collection:
        collection.objects.link(brick)
    for part in ('roof','pole','flag'):
        objects[prefix+part].location.z += top.location.z - objects[prefix+"3"].location.z
red, blue = objects['car_red'], objects['car_blue']
red.location, blue.location = blue.location.copy(), red.location.copy()
objects.remove(objects['loose_brick'], do_unlink=True)

