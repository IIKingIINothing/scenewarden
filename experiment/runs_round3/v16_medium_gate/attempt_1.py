import bpy
objects = bpy.data.objects
for i in (6,7):
    pairs = [('deck_bay.004', f'deck_bay.{i-1:03d}')]
    for part in ('rail','jpost','rope'):
        for side in 'LR':
            pairs.append((f'{part}_{side}5',f'{part}_{side}{i}'))
    for source,name in pairs:
        orig = objects[source]
        copy = orig.copy()
        copy.name = name
        copy.location.y += 2*(i-5)
        for collection in orig.users_collection:
            collection.objects.link(copy)
boat = objects['rowboat_old']
for child in tuple(boat.children):
    objects.remove(child,do_unlink=True)
objects.remove(boat,do_unlink=True)
