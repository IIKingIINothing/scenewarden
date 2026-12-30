import bpy
O = bpy.data.objects
O['Lifeboat_Hull'].location.x += 3
O.remove(O['Locker_P2_Lid']); O.remove(O['Locker_P2'])
