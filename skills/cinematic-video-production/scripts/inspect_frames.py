#!/usr/bin/env python3
"""Native crops, same camera and frame. First row before if supplied. No score."""
from pathlib import Path
from fractions import Fraction
import argparse, hashlib, json, os, shutil, subprocess as sp, sys

ROOT = Path(__file__).resolve().parents[1]


def require(ok, error):
    if not ok:
        raise ValueError(error)


def identity(path):
    sha=hashlib.sha256()
    with path.open('rb') as src:
        for block in iter(lambda: src.read(1<<20),b''):
            sha.update(block)
    return sha.hexdigest()


def media(path):
    p=path.expanduser().resolve(strict=True)
    require(p.is_file() and p.suffix.lower() in {'.mov','.mp4','.m4v','.mkv','.webm'},
            'provide a local review video')
    probe=['ffprobe','-v','error','-protocol_whitelist','file','-threads','2',
           '-select_streams','v','-show_streams','-of','json',str(p)]
    tracks=json.loads(sp.check_output(probe))['streams']
    require(len(tracks)==1,'use one video stream')
    v=tracks[0]
    require(v.get('sample_aspect_ratio','1:1') in ('1:1','N/A')
            and not any(d.get('rotation',0) for d in v.get('side_data_list',[])),
            'use an upright square-pixel review copy')
    require(v.get('color_transfer') not in ('smpte2084','arib-std-b67'),
            'make a display-referred SDR review copy first')
    r=Fraction(v['avg_frame_rate'])
    require(r>0 and r==Fraction(v['r_frame_rate']),'use a constant-rate review video')
    return p,v['width'],v['height'],r


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('movie',type=Path)
    a.add_argument('output',type=Path,help='unused folder outside the source tree')
    a.add_argument('--frames',required=True,help='zero-based, ordered positions e.g. 181,185,189')
    a.add_argument('--crop',required=True,help='x,y,width,height in source pixels')
    a.add_argument('--before',type=Path,help='optional matched source, same framing and fps')
    a.add_argument('--offset',type=int,default=0,help='before frame = movie frame + offset')
    a.add_argument('--motion',help='optional half-open range for a real-speed native crop movie')
    args=a.parse_args()
    require(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg and ffprobe required')
    movies=([media(args.before)] if args.before else [])+[media(args.movie)]
    require(args.before or args.offset==0,'--offset applies to --before only')
    _,w,h,fps=movies[-1]
    require(all(m[1:]==(w,h,fps) for m in movies),'match dimensions and cadence, never stretch a comparison')
    frames=list(map(int,args.frames.split(',')))
    require(0<len(frames)<=8 and frames==sorted(set(frames)) and min(frames)>=0,
            'select 1..8 unique increasing frames')
    x,y,cw,ch=map(int,args.crop.split(','))
    require(min(x,y)>=0 and min(cw,ch)>0 and x+cw<=w and y+ch<=h,
            'crop extends outside the source')
    require(cw*ch*len(frames)*len(movies)<=36_000_000,'reduce the crop or frame count')
    if args.motion:
        start,end=map(int,args.motion.split(':'))
        require(0<=start<end and cw%2==ch%2==0,
                'use a nonempty range and even output dimensions for motion')
    records=[]
    cmd=['ffmpeg','-nostdin','-v','error','-xerror','-n','-filter_complex_threads','1']
    base=cmd.copy()
    for i,(p,_,_,_) in enumerate(movies):
        offset=args.offset if i==0 and args.before else 0
        indices=[k+offset for k in frames]
        require(min(indices)>=0,'negative frame after offset')
        row=dict(row=i+1,role='before' if i==0 and args.before else 'candidate',
                 source=p.name,sha256=identity(p),frames=indices)
        if args.motion:
            require(start+offset>=0,'motion begins before source')
            row['motion']=[start+offset,end+offset]
        records.append(row)
        cmd+=['-protocol_whitelist','file','-threads','2','-i',str(p)]
    out=args.output.expanduser()
    require(not os.path.lexists(out),'output folder exists')
    out=out.resolve()
    require(ROOT not in out.parents and out!=ROOT and out.parent.is_dir(),
            'create a new folder outside the skill in an existing project')
    out.mkdir()
    # Each selected frame is emitted separately before tiling. A missing
    # last frame must be an error, not an attractive blank or repeated tile.
    for i,row in enumerate(records):
        sel='+'.join('eq(n\\,'+str(k)+')' for k in row['frames'])
        graph=(f"[{i}:v:0]trim=end_frame={row['frames'][-1]+1},select={sel},"
               f"format=rgb24,crop={cw}:{ch}:{x}:{y}:exact=1,setpts=N/TB[still]")
        pattern=out/f'row-{i+1}-%02d.png'
        one=base+['-protocol_whitelist','file','-threads','2','-i',str(movies[i][0])]
        sp.run(one+['-filter_complex',graph.replace(f'[{i}:v:0]','[0:v:0]'),'-map','[still]',
                    '-fps_mode','passthrough','-threads','1',str(pattern)],check=True)
        require(all((out/f'row-{i+1}-{k+1:02d}.png').is_file() for k in range(len(frames))),
                'missing requested frame, discard incomplete review')
    tile=base.copy()
    for i in range(len(records)):
        tile+=['-threads','1','-i',str(out/f'row-{i+1}-%02d.png')]
    graph=[f'[{i}:v]tile={len(frames)}x1:nb_frames={len(frames)}:padding=2:color=0x171717[t{i}]'
           for i in range(len(records))]
    graph+=['[t0][t1]vstack=2[final]' if args.before else '[t0]null[final]']
    sp.run(tile+['-filter_complex',';'.join(graph),'-map','[final]','-frames:v','1',
                 '-threads','1',str(out/'native.png')],check=True)
    if args.motion:
        graph=[]
        for i,row in enumerate(records):
            a0,b0=row['motion']
            graph.append(f'[{i}:v:0]trim=start_frame={a0}:end_frame={b0},setpts=PTS-STARTPTS,'
                         f'format=yuv444p,crop={cw}:{ch}:{x}:{y}:exact=1[t{i}]')
        graph+=['[t0][t1]vstack=inputs=2:shortest=1[final]' if args.before else '[t0]null[final]']
        video=out/'motion.mp4'
        sp.run(cmd+['-filter_complex',';'.join(graph),'-map','[final]','-an','-fps_mode','passthrough',
                    '-c:v','libx264','-pix_fmt','yuv420p','-crf','12','-threads','2',
                    '-movflags','+faststart',str(video)],check=True)
        v=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0',
                      '-show_streams','-of','json',str(video)]))['streams'][0]
        require(int(v['nb_read_frames'])==end-start and Fraction(v['avg_frame_rate'])==fps,
                'missing motion or changed cadence, discard incomplete review')
    for (p,_,_,_),row in zip(movies,records):
        require(identity(p)==row['sha256'],'source changed during review')
    with (out/'review.json').open('x',encoding='utf8') as f:
        json.dump(dict(top_to_bottom=records,xywh=[x,y,cw,ch],fps=str(fps),
                       note='No scale, no retiming. Verify camera, edit and colour alignment by eye.'),
                  f,ensure_ascii=False,indent=2)
    print('Open',out/'native.png')
    if args.motion:print('Play at 1x',out/'motion.mp4')


if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,ZeroDivisionError,sp.CalledProcessError) as exc:
        sys.exit('inspect_frames: '+str(exc))
