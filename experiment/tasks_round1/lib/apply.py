import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]
exec(compile(open(a[0]).read(), a[0], 'exec'), {'__name__': '__main__', '__file__': a[0]})
bpy.ops.wm.save_as_mainfile(filepath=a[1], copy=True, compress=False)
