#!/usr/bin/env python3
"""Locate the in-package film, verify it, or compare two actions at normal speed."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, struct, subprocess as sp, sys
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[1]
FILM=ROOT/'references'/'film'
def need(value,msg):
    if not value:raise ValueError(msg)
def file(name):
    p=FILM/name
    need(p.is_file() and p.resolve().parent==FILM.resolve() and not p.is_symlink(), f'missing or nonlocal {name}')
    return p
def locate(data,i):
    for key,(first,stop) in data['chapters'].items():
        if first<=i<stop:return key,i-first
    raise ValueError('frame must be in 0..2999')
def probe(p,count=False):
    cmd=['ffprobe','-v','error','-protocol_whitelist','file','-threads','2','-show_streams','-of','json']
    if count:cmd+=['-count_frames']
    return json.loads(sp.check_output([*cmd,str(p)]))['streams']
def character_study(decode=False,show=False):
    folder=ROOT/'references'/'observatory'
    manifest=folder/'index.json'
    need(folder.resolve()==folder and manifest.is_file() and not manifest.is_symlink(),
         'missing or nonlocal character study')
    entries=json.loads(manifest.read_text(encoding='utf8'))
    groups=[
        ('artwork',('Hero.png','B-Experiment.png')),
        ('development',('Sheet-V1-grid0.jpg','Sheet-V7-grid0.jpg','Act-V11-1438.png',
                        'Act-V11-665.png','Act-V11-763.png','Act-V11-824.png'))]
    need(isinstance(entries,dict) and set(entries)=={n for _,names in groups for n in names},
         'incomplete character study')
    if show:
        print('Open',ROOT/'references'/'characters.md')
        print('Still images only. Development frames are NOT approved results or evidence of 1x playback.')
    for role,names in groups:
        for name in names:
            p=folder/name
            info=entries[name]
            need(isinstance(info,dict) and info.get('role')==role, name+' wrong study role')
            need(p.is_file() and not p.is_symlink() and
                 hashlib.sha256(p.read_bytes()).hexdigest()==info.get('sha256'),name+' missing or changed')
            if decode:
                tracks=probe(p,True)
                need(len(tracks)==1 and tracks[0]['codec_type']=='video' and
                     [tracks[0]['width'],tracks[0]['height']]==info.get('size') and
                     int(tracks[0]['nb_read_frames'])==1,name+' invalid still')
            if show:print(' ',role,p)
    return len(entries)

def checked(data,decode):
    hashes=data['sha256']
    need(len(hashes)==21,'incomplete media manifest')
    for name,expected in hashes.items():
        buf=file(name).read_bytes()
        need(hashlib.sha256(buf).hexdigest()==expected,'reference changed: '+name)
        if name.endswith('.png'):
            need(struct.unpack('>II',buf[16:24])==(1920,1080),'stills must be native HD')
    pos=0
    for key,(i,j) in data['chapters'].items():
        need(pos==i and i<j,'chapter discontinuity')
        name=key+'.mp4'
        need(name in hashes,'unverified clip')
        if decode:
            tracks=probe(file(name),True)
            need(len(tracks)==1,'unexpected track')
            v=tracks[0]
            need(v['codec_type']=='video' and v['codec_name']=='h264' and (v['width'],v['height'])==(1280,720)
                and v['color_space']=='bt709' and F(v['avg_frame_rate'])==F(v['r_frame_rate'])==30
                and F(v['start_time'])==0 and int(v['nb_read_frames'])==j-i
                and int(v['duration_ts'])*F(v['time_base'])==F(j-i,30),name+' invalid timing or format')
        pos=j
    need(pos==data['frames']==3000 and data['fps']==30,'bad film duration')
    for topic,x in data['studies'].items():
        need(x['sheet']+'.jpg' in hashes and locate(data,x['frame'])[0]==x['clip'],topic+' missing anchor')
        for i in x['frames']:locate(data,i)
    demos=ROOT/'references'/'examples'
    registry=json.loads((demos/'index.json').read_text(encoding='utf8'))
    need(set(registry)=={'first-light.mp4','underwater.mp4','ripple-pair.mp4','still-air.mp4'},'example set incomplete')
    for name,x in registry.items():
        p=demos/name
        need(p.is_file() and not p.is_symlink() and hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],name+' changed')
        if decode:
            tracks=probe(p,True)
            need([s['codec_type'] for s in tracks]==(['video','audio'] if x['audio'] else ['video']),name+' unexpected streams')
            v=tracks[0]
            need([v['width'],v['height']]==x['size'] and int(v['nb_read_frames'])==x['frames']
                and F(v['avg_frame_rate'])==F(v['r_frame_rate'])==30 and F(v['start_time'])==0
                and int(v['duration_ts'])*F(v['time_base'])==F(x['frames'],30),name+' invalid example')
            if x['audio']:
                a=tracks[1]
                need(a['channels']==2 and int(a['sample_rate'])==48000 and F(a['start_time'])==0
                     and int(a['duration_ts'])*F(a['time_base'])==F(x['frames'],30),name+' invalid sound')
    worlds=ROOT/'references'/'worlds'
    study=json.loads((worlds/'index.json').read_text(encoding='utf8'))
    required={'glass.jpg':1,'basin.jpg':1,'village.jpg':1,'passes.jpg':1,'motion.mp4':300,'locked.mp4':70,
              'workshop-pair.jpg':1,'workshop.mp4':60,'wet-contact.jpg':1,'alpine.jpg':1,'alpine.mp4':60}
    need(set(study)==set(required),'incomplete realism studies')
    for name,x in study.items():
        p=worlds/name
        need(p.is_file() and not p.is_symlink() and hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],
             name+' missing or changed')
        need(x['frames']==required[name],name+' unexpected extent')
        if decode:
            tracks=probe(p,True)
            need(len(tracks)==1 and tracks[0]['codec_type']=='video',name+' should be silent')
            v=tracks[0]
            need([v['width'],v['height']]==x['size'] and int(v['nb_read_frames'])==required[name],
                 name+' invalid size or frame count')
            if name.endswith('.mp4'):
                need(F(v['avg_frame_rate'])==F(v['r_frame_rate'])==30 and F(v['start_time'])==0 and
                     v['color_space']=='bt709' and int(v['duration_ts'])*F(v['time_base'])==F(required[name],30),
                     name+' invalid timebase or colour')
    still_count=character_study(decode)
    print('verified',len(hashes),'film assets /',pos,'frames /',len(data['studies']),'studies /',len(registry),'examples /',len(study),'realism studies /',still_count,'character stills',
          '(with decode)' if decode else '(SHA-256, no decode)')
def world_guide():
    print('Open',ROOT/'references'/'realism.md')
    for kind,frames,files in [('materials',[235,790],['glass.jpg']),
                              ('ground',[2030,2500],['passes.jpg','basin.jpg']),
                              ('support',[829,2500],['alpine.jpg','alpine.mp4']),
                              ('water',[666],['workshop-pair.jpg','wet-contact.jpg','workshop.mp4']),
                              ('life',[829],['village.jpg','motion.mp4','locked.mp4'])]:
        print(kind)
        for n in frames:print('  benchmark',file(f'F{n:04d}.png'))
        for name in files:print('  study',ROOT/'references'/'worlds'/name)
    print('Pairs: initial above, revised below. Passes: clay, material, then film.')
def guide(d,topic):
    print('Open',file('overview.jpg'))
    if topic is None:
        for name,r in d['studies'].items():
            print(f"  {name:10s} F{r['frame']:04d}   {r['question']}")
        print('For material, terrain and inhabited world examples use: benchmark.py world')
        print('Local tools',', '.join(f"{x}={shutil.which(x) or 'missing'}"for x in ['ffmpeg','ffprobe','c++']))
        print('Blender',shutil.which('blender') or ('macOS app' if Path('/Applications/Blender.app/Contents/MacOS/Blender').exists() else 'supply path for optional miniatures'))
        return
    r=d['studies'][topic]
    print(r['question'])
    print('Open',file(r['sheet']+'.jpg'))
    for n in r['frames']:
        key,i=locate(d,n)
        frame=f'F{n:04d}.png'
        print(f'F{n:04d}  {key}.mp4  local frame {i:3d}  {i/30:.3f}s',file(frame) if frame in d['sha256'] else '')
    print('Use real motion at 1x. Frame numbers are zero-based.')
def output(p):
    need(p.suffix.lower()=='.mp4' and not os.path.lexists(p),'use an unused .mp4 path')
    p=p.resolve()
    need(p.parent.is_dir() and ROOT not in p.parents,'choose an existing work directory outside the skill')
    return p
def compare(d,a):
    r=d['studies'][a.topic]
    x=r['frame'] if a.reference is None else a.reference
    key,idx=locate(d,x)
    p=a.candidate.resolve(strict=True)
    need(p.is_file() and p.suffix.lower() in ('.mp4','.mov','.mkv','.webm','.m4v'),'local video required')
    dst=output(a.out)
    v=[s for s in probe(p) if s['codec_type']=='video']
    need(len(v)==1,'provide one video stream')
    v=v[0]
    need(F(v['avg_frame_rate'])==F(v['r_frame_rate'])==30 and v.get('sample_aspect_ratio','1:1') in ('1:1','N/A'),
         'use a square pixel 30 fps proof. For other rates compare originals independently at 1x')
    need(v.get('color_transfer') not in ('smpte2084','arib-std-b67'),'make an SDR review copy before comparing')
    need(a.before>=0 and a.after>=0 and a.before+a.after>0,'request at least two frames')
    n=a.before+1+a.after
    y=a.at
    need(y>=a.before and ('nb_frames' not in v or y+a.after<int(v['nb_frames'])),'not enough candidate handles')
    need(0<=x-a.before and x+a.after<d['frames'],'not enough reference handles')
    need(1<=a.threads<=256,'invalid thread count')
    cmd=['ffmpeg','-nostdin','-hide_banner','-v','error','-xerror','-n','-filter_complex_threads','1']
    def append(path):
        cmd.extend(['-protocol_whitelist','file','-threads',str(min(a.threads,2)),'-i',str(path)])
    parts=[];graph=[]
    for name,(i,j) in d['chapters'].items():
        first=max(i,x-a.before);stop=min(j,x+a.after+1)
        if stop<=first:continue
        k=len(parts);append(file(name+'.mp4'))
        parts.append(f'[r{k}]')
        graph.append(f'[{k}:v:0]trim=start_frame={first-i}:end_frame={stop-i},settb=1/30,setpts=N[r{k}]')
    count=len(parts)
    graph.append(''.join(parts)+f'concat=n={count}:v=1:a=0,scale=768:432,format=yuv420p,setsar=1,settb=1/30,setpts=N[left]')
    append(p)
    graph.append(f'[{count}:v:0]trim=start_frame={y-a.before}:end_frame={y+a.after+1},'
                 'scale=768:432:force_original_aspect_ratio=decrease:force_divisible_by=2:out_color_matrix=bt709,'
                 'pad=768:432:(ow-iw)/2:(oh-ih)/2,format=yuv420p,setsar=1,settb=1/30,setpts=N[right]')
    graph.append('[left][right]hstack=inputs=2:shortest=1[out]')
    sp.run(cmd+['-filter_complex',';'.join(graph),'-map','[out]','-an','-enc_time_base:v','1/30','-fps_mode','passthrough',
           '-threads',str(a.threads),'-c:v','libx264','-preset','fast','-crf','15','-color_primaries','bt709','-color_trc','bt709',
           '-colorspace','bt709','-movie_timescale','30000','-video_track_timescale','30000','-movflags','+faststart',str(dst)],check=True)
    video=probe(dst,True)[0]
    need(int(video['nb_read_frames'])==n and F(video['avg_frame_rate'])==30 and
         int(video['duration_ts'])*F(video['time_base'])==F(n,30),'incomplete comparison, do not use output')
    print(f'Left reference F{x} | right candidate F{y} | aligned at pair frame {a.before} | {n} frames | silent | {dst}')
def main():
    d=json.loads(file('index.json').read_text())
    c=argparse.ArgumentParser(description=__doc__)
    m=c.add_subparsers(dest='action')
    g=m.add_parser('study',help='find a matching clip, visual notes and local frame offsets')
    g.add_argument('topic',choices=d['studies'])
    m.add_parser('world',help='find the paired material, terrain and world examples')
    m.add_parser('character',help='locate character artwork and unapproved development stills')
    k=m.add_parser('check',help='validate offline reference assets')
    k.add_argument('--decode',action='store_true',help='also decode chapters, demos, realism studies and character stills using ffprobe')
    q=m.add_parser('pair',help='silent reference left, candidate right. SDR 30 fps CFR review only')
    q.add_argument('topic',choices=d['studies']);q.add_argument('candidate',type=Path);q.add_argument('out',type=Path)
    q.add_argument('--at',type=int,required=True,help='zero-based event frame in candidate')
    q.add_argument('--threads',type=int,default=3,help='worker count per codec')
    q.add_argument('--reference',type=int,help='override topic anchor, global frame number')
    q.add_argument('--before',type=int,default=15);q.add_argument('--after',type=int,default=14)
    a=c.parse_args()
    if a.action=='check':checked(d,a.decode)
    elif a.action=='world':world_guide()
    elif a.action=='character':character_study(show=True)
    elif a.action=='pair':compare(d,a)
    else:guide(d,getattr(a,'topic',None))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,ArithmeticError,sp.SubprocessError) as exc:
        sys.exit('benchmark: '+str(exc))
