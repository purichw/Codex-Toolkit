#!/usr/bin/env python3
"""Render a self-contained valley study. macOS Metal, clang++, NumPy, cv2 and FFmpeg.
Range A:B is half-open 30 fps video. Comma-separated poses are native PNGs.
"""
import argparse, hashlib, json, os, shutil, subprocess as sp, sys, time
from pathlib import Path
from fractions import Fraction

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[1]
MESH = ('../ground.py', 'life.py', 'model.py', 'settlement.py', 'weathering.py')
RENDER = ('film.mm','scene.metal','surfaces.metal','optic.metal','render.py')
LOOKS = ('film','material','clay')


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as fp:
        for buf in iter(lambda: fp.read(1<<20), b''):
            sha.update(buf)
    return sha.hexdigest()


def record(file, content):
    with file.open('x', encoding='utf8') as fp:
        json.dump(content,fp,ensure_ascii=False,indent=2,allow_nan=False)


def span(expr):
    if ':' in expr:
        a,b=map(int,expr.split(':'))
        require(0<=a<b<=300,'use 0 <= start < stop <= 300')
        return list(range(a,b)),True
    indices=list(map(int,expr.split(',')))
    require(len(indices)==len(set(indices)) and all(0<=i<300 for i in indices),
            'choose distinct poses from 0..299')
    return indices,False


def shot(frame):
    return int(frame>=84)+int(frame>=145)


def normalized(folder):
    dest = folder.expanduser()
    require(not os.path.lexists(dest),'use an unused output folder')
    dest = dest.resolve()
    require(dest.parent.is_dir() and ROOT not in dest.parents and dest!=ROOT,
            'choose a new folder outside the source tree in an existing directory')
    return dest


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--width',type=int,default=960)
    p.add_argument('--samples',type=int,default=6)
    p.add_argument('--frames',default='115,185,290')
    p.add_argument('--look',choices=LOOKS,default='film')
    p.add_argument('--lock-camera',type=int,metavar='FRAME')
    p.add_argument('--lock-world',type=int,metavar='FRAME')
    p.add_argument('--reuse',type=Path,help='an earlier local take with matching geometry sources')
    p.add_argument('--threads',type=int,default=2,help='encoder threads')
    a=p.parse_args()
    dest=normalized(a.output)
    frames,video=span(a.frames)
    w,h=a.width,a.width*5//12
    require(96<=w<=4080 and not w%24,'width must be 96..4080 and divisible by 24')
    require(1<=a.samples<=64 and 1<=a.threads<=32,'use 1..64 samples and 1..32 encoder threads')
    for lock in (a.lock_camera,a.lock_world):
        if lock is not None:
            require(0<=lock<300 and all(shot(i)==shot(lock) for i in frames),
                    'keep locks inside a single shot (0:84, 84:145 or 145:300)')
    require(sys.platform=='darwin','requires macOS Metal, otherwise use the original Cycles stage')
    require(all(shutil.which(c) for c in ['clang++','ffmpeg','ffprobe']),
            'requires clang++, ffmpeg and ffprobe')
    signature={f:digest(SRC/f) for f in MESH+RENDER}
    if a.reuse:
        prev=a.reuse.expanduser().resolve(strict=True)
        meta=json.loads((prev/'mesh.json').read_text(encoding='utf8'))
        require(all(meta['sources'][name]==signature[name] for name in MESH),
                'geometry sources changed, build a fresh take without --reuse')
        for f in ['world.bin','support.json']:
            require((prev/f).is_file() and digest(prev/f)==meta[f], 'stale geometry or report')
    else:
        import numpy, cv2
    dest.mkdir()
    start=time.monotonic()
    if a.reuse:
        # Only a local geometry cache is referenced. Code is always built from current source.
        (dest/'world.bin').symlink_to((prev/'world.bin').resolve(strict=True))
        shutil.copyfile(prev/'support.json',dest/'support.json')
    else:
        sp.run([sys.executable,'-B',str(SRC/'life.py')],cwd=dest,check=True)
    report=json.loads((dest/'support.json').read_text(encoding='utf8'))
    require(report['checked']==len(report['foundations'])>0
            and all(f['supported'] for f in report['foundations']), 'foundation check failed')
    record(dest/'mesh.json',dict(sources={n:signature[n] for n in MESH},
                                 **{f:digest(dest/f) for f in ('world.bin','support.json')}))
    for name in RENDER[1:-1]:
        shutil.copyfile(SRC/name,dest/name)
    sp.run(['clang++','-std=c++17','-O3','-fobjc-arc','-framework','Metal',
            '-framework','Foundation',str(SRC/'film.mm'),'-o','film'],cwd=dest,check=True)
    mark=time.monotonic()
    cmd=['./film','pipe',str(w),str(a.samples),'1',','.join(map(str,frames)),
         str(-1 if a.lock_camera is None else a.lock_camera),
         str(-1 if a.lock_world is None else a.lock_world),str(LOOKS.index(a.look))]
    ff=['ffmpeg','-v','error','-nostdin','-n','-xerror','-filter_threads','1',
        '-f','rawvideo','-pixel_format','bgra','-video_size',f'{w}x{h}','-framerate','30','-i','pipe:0',
        '-an','-threads',str(a.threads)]
    with sp.Popen(cmd,cwd=dest,stdout=sp.PIPE) as proc:
        try:
            if video:
                action=ff+['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                    '-c:v','libx264','-crf','14','-preset','fast','-color_primaries','bt709',
                    '-color_trc','bt709','-colorspace','bt709','-movflags','+faststart','take.mp4']
                status=sp.run(action,stdin=proc.stdout,cwd=dest)
                proc.stdout.close()
                require(proc.wait()==0, 'renderer failed. Check the local Metal device and shader log')
                status.check_returncode()
            else:
                for index in frames:
                    data=proc.stdout.read(w*h*4)
                    require(len(data)==w*h*4,'incomplete frame, check renderer stderr and Metal access')
                    sp.run(ff+['-frames:v','1','-pix_fmt','rgb24',f'F{index:04d}.png'],
                           input=data,cwd=dest,check=True)
                require(proc.stdout.read(1)==b'' and proc.wait()==0,'unexpected additional frame or error')
        finally:
            proc.stdout.close()
    if video:
        v=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0',
                    '-show_streams','-of','json',str(dest/'take.mp4')]))['streams'][0]
        require((v['width'],v['height'])==(w,h) and int(v['nb_read_frames'])==len(frames)
             and Fraction(v['avg_frame_rate'])==Fraction(v['r_frame_rate'])==30
             and int(v['duration_ts'])*Fraction(v['time_base'])==Fraction(len(frames),30),
             'invalid frame count or timing')
    require(all(digest(SRC/f)==signature[f] for f in MESH+RENDER),'source changed during take')
    record(dest/'take.json',dict(frames=frames,look=a.look,samples=a.samples,
        width=w,height=h,fps=30,lock_camera=a.lock_camera,lock_world=a.lock_world,
        mesh_reused=bool(a.reuse),sources=signature,
        seconds_setup=round(mark-start,3),seconds_render_verify=round(time.monotonic()-mark,3)))
    print('Checked',len(frames),'frames in',dest,'in',round(time.monotonic()-start,2),'s')


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError,KeyError,ImportError,sp.CalledProcessError) as exc:
        sys.exit('valley: '+str(exc))
