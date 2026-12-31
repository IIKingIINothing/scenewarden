import bpy; D = bpy.data.objects
me = D['jet'].data.copy(); D['jet'].data = me
for v in me.vertices: v.co.z *= 2
k = D['spray_top']; k.driver_remove('location', 2); c = k.constraints.new('COPY_LOCATION'); c.target = D['jet']
g = D['jet'].vertex_groups.new(name='tip'); g.add([v.index for v in me.vertices if v.co.z > 1], 1, 'REPLACE'); c.subtarget = 'tip'
