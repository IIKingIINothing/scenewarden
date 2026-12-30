import bpy
exec(open('/srv/blind2/u03/good.py').read().replace("for v in st.data.vertices: v.co.y *= (L + .6) / L","for v in st.data.vertices: v.co.y += .6 if v.co.y > 1 else 0"))
