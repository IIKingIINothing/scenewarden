import bpy
s = bpy.data.objects['Stair_Settings']
s['riser_mm'] = 200.0
s.update_tag()
