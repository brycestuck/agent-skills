"""Render a single-variable comparison in an unsaved background session."""
import argparse, math, sys
from pathlib import Path
import bpy
from mathutils import Matrix, Vector
p = argparse.ArgumentParser()
p.add_argument('new_folder', type=Path)
p.add_argument('--light',required=True)
p.add_argument('--angles',type=float,nargs='+',default=[0,45,90,135,165])
p.add_argument('--pivot',type=float,nargs=3,metavar=('X','Y','Z'),default=[0,0,0])
p.add_argument('--width',type=int,default=640)
p.add_argument('--samples',type=int,default=8)
p.add_argument('--frame',type=int)
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
if not bpy.app.background: p.error('Use a background Blender process.')
s=bpy.context.scene
s.frame_set(s.frame_current if args.frame is None else args.frame)
lamp=s.objects.get(args.light)
lights=', '.join(sorted(o.name for o in s.objects if o.type=='LIGHT')) or 'none'
if lamp is None or lamp.type!='LIGHT': p.error(f'No light named {args.light!r}. Lights in this scene: {lights}.')
if s.camera is None: p.error('Set an active camera in the scene first.')
if lamp.constraints or lamp.animation_data: p.error('Choose a lamp without its own constraints or animation.')
if min(args.width,args.samples)<1: p.error('Width and samples must be positive.')
args.new_folder.mkdir(parents=True,exist_ok=False)
s.render.use_compositing=False
s.render.use_sequencer=False
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.resolution_y=max(1,round(s.render.resolution_y*args.width/s.render.resolution_x))
s.render.resolution_x=args.width
s.render.resolution_percentage=100
s.render.use_file_extension=True
s.cycles.samples=args.samples
s.cycles.device='CPU'
start=lamp.matrix_world.copy()
pivot=Matrix.Translation(Vector(args.pivot))
for k,a in enumerate(args.angles):
    m=pivot @ Matrix.Rotation(-math.radians(a),4,'Z') @ pivot.inverted() @ start
    lamp.matrix_world=m
    bpy.context.view_layer.update()
    if (lamp.matrix_world.translation-m.translation).length>0.0001: raise RuntimeError('Rig overrides light position.')
    s.render.filepath=str((args.new_folder/f'{k:02d}_{a:g}deg.png').resolve())
    bpy.ops.render.render(write_still=True)
