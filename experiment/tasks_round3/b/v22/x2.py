import bpy; D = bpy.data.objects; o = D['seats_row1']; seat = o.data; c = bpy.data.collections['Stand']; p = o.location.copy(); D.remove(o)
for b in range(2):
    for i in range(16): q = D.new('front_seat', seat); c.objects.link(q); q.location = (p.x - .35, p.y + b * 10.1 + i * .56, p.z)
