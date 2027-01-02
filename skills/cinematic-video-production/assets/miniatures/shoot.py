"""Isolated Blender entry. Always launch through scripts/render.py."""
import sys, os, json, time, hashlib, math
from pathlib import Path
sys.dont_write_bytecode = True
if '--' not in sys.argv:
    raise RuntimeError('use scripts/render.py from a fresh process')
start = time.monotonic()
args = json.loads(sys.argv[sys.argv.index('--')+1])
out = Path(args['folder'])
batch = args['batch']
opt = args['settings']
if (not out.is_dir() or any((out/f'f{k:05d}.png').exists() for k in batch)):
    raise FileExistsError('new outputs required')
os.environ.update(CONTACT='1', THIN_CREMA='1', SERVICE='1', CABINS='1',
                  HOT='1', DOLLY='1', STEAM='1')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy, studio
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError('use Blender factory background mode with no project open')
try:
    scene, cam = studio.config(opt['width'], opt['samples'], opt['threads'], opt['device'])
except (AssertionError, TypeError, RuntimeError) as reason:
    if opt['device']=='METAL':
        raise RuntimeError('Blender Metal setup failed. If there is no accessible GPU, '
                           'use --device CPU in a fresh output folder. Do not resume with a different device.') from reason
    raise
scene.frame_end = opt['length'] - 1
scene.cycles.use_adaptive_sampling = opt['samples'] >= 16
if scene.cycles.use_adaptive_sampling:
    scene.cycles.adaptive_min_samples = 16
    scene.cycles.adaptive_threshold = .018
scene.render.use_overwrite = False
scene.render.image_settings.color_depth = '8'
scene.render.image_settings.color_mode='RGB'
if opt['stage']=='city':
    import city as stage
elif opt['stage'] in ('original','workshop'):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'original'))
    if opt['stage']=='workshop':
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'workshop'))
    import shot as stage
else:
    import relay as stage
step = stage.build(scene, cam, opt)
def camera_pose():
    return (cam.matrix_world.copy(),cam.data.lens,cam.data.dof.focus_distance,
            cam.data.dof.aperture_fstop,scene.view_settings.exposure)
def use_camera(p):
    cam.matrix_world,cam.data.lens,cam.data.dof.focus_distance,cam.data.dof.aperture_fstop,scene.view_settings.exposure=p
    bpy.context.view_layer.update()
diagnostic = None
locked = None
if opt['lock_camera'] is not None:
    step(opt['lock_camera'])
    locked = camera_pose()
print('STAGE',opt['stage'],'ready',len(scene.objects),'objects',round(time.monotonic()-start,3),'s',flush=True)
for k in batch:
    t=time.monotonic()
    fp=out/f'f{k:05d}.png'
    if fp.exists() or fp.is_symlink():
        raise FileExistsError(fp)
    data=step(k)
    if locked is not None:
        use_camera(locked)
    if opt['freeze_world'] is not None:
        moving=camera_pose()
        data=step(opt['freeze_world'])
        use_camera(moving)
    if opt.get('look','film')!='film':
        if diagnostic is None:
            from lookdev import diagnostic as make_study
            diagnostic=make_study(scene,cam,opt['look'])
        diagnostic()
    # Describe the pose actually rendered, not the camera that would
    # have travelled through the scene without the diagnostic overrides.
    camera_frame=opt['lock_camera'] if locked is not None else k
    world_frame=k if opt['freeze_world'] is None else opt['freeze_world']
    if opt['stage']=='relay':
        data['azimuth']=math.atan2(cam.location.x,-cam.location.y)
    elif opt['stage']=='city':
        import pace
        data['camera_clock']=pace.camera(camera_frame)
        data['authored_world_target_distance']=data.pop('target_distance')
    if opt['blend']:
        dest=out/f'pose{k:05d}.blend'
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        scene.render.filepath='//pose'
        scene.frame_start=scene.frame_end=k
        bpy.ops.wm.save_as_mainfile(filepath=str(dest),copy=True,compress=True)
    scene.render.filepath=str(fp)
    draw=time.monotonic()
    bpy.ops.render.render(write_still=True)
    pixels=fp.read_bytes()
    if not pixels.startswith(b'\x89PNG\r\n\x1a\n'):
        raise ValueError('missing PNG file')
    row=dict(frame=k, camera_frame=camera_frame,world_frame=world_frame,
             sha256=hashlib.sha256(pixels).hexdigest(), size=len(pixels),
             elapsed_frame_s=round(time.monotonic()-t,5), setup_pose_s=round(draw-t,5),
             camera=[*cam.location,*cam.rotation_euler,cam.data.lens,cam.data.dof.focus_distance,cam.data.dof.aperture_fstop],
             channels=data, build=bpy.app.version_string)
    with (out/'time.jsonl').open('a',encoding='utf-8') as f:
        f.write(json.dumps(row,allow_nan=False)+'\n')
    print('POSE',k,row['elapsed_frame_s'],'seconds',flush=True)
