import bpy
# keep opened state driven, but the slide itself is lengthened by an additive transformation constraint; readers moved to a proxy
D=bpy.data.objects; s=D['Shutter']; p=bpy.data.objects.new('ShutterProxy',None); bpy.context.scene.collection.objects.link(p); p.parent=s.parent; p.location=s.location
f=p.animation_data_create().drivers.from_existing(src_driver=s.animation_data.drivers[0])
for ad in [D['Gantry'].animation_data]+[D[f'WallLamp_{i}'].data.animation_data for i in range(1,5)]: ad.drivers[0].driver.variables[0].targets[0].id=p
s.animation_data.drivers[0].driver.expression+=' * 1.5'; s.constraints[0].mute=True
