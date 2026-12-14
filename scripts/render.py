"""Headless render. Usage: blender -b scenes/film_new.blend -P scripts/render.py -- renders/out_"""
import sys, bpy
out = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "//renders/frame_"
bpy.context.scene.render.filepath = out
bpy.ops.render.render(animation=True)
