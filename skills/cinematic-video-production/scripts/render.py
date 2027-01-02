#!/usr/bin/env python3
"""Render an editable Cycles stage in a clean subprocess. Use an unused work directory."""
from pathlib import Path
import argparse, hashlib, json, math, os, shutil, subprocess as sp, sys
root=Path(__file__).resolve().parents[1]
kit=root/'assets'/'miniatures'
def guard(ok,msg):
    if not ok: raise ValueError(msg)

def save(p,d):
    with p.open('x',encoding='utf8') as f:json.dump(d,f,ensure_ascii=False,indent=2)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def blender(path=None):
    for b in ([path] if path else [shutil.which('blender'),'/Applications/Blender.app/Contents/MacOS/Blender']):
        if b and Path(b).is_file():return str(Path(b).resolve())
    raise ValueError('Blender required for this scene. Use --blender PATH (tested on Blender 5.3.1).')

def parseframes(s):
    if ',' in s:r=list(map(int,s.split(',')))
    elif ':' in s:
        a,b=map(int,s.split(':'))
        guard(b-a<=10000,'excessive range')
        r=list(range(a,b))
    else:r=[int(s)]
    guard(r and sorted(set(r))==r,'use increasing frame numbers or a half-open range')
    return r

def main():
    c=argparse.ArgumentParser(description=__doc__)
    sources={'city':kit/'city.py','relay':kit/'relay.py','original':root/'assets/original/shot.py',
             'workshop':root/'assets/workshop/shot.py'}
    c.add_argument('stage',choices=[name for name,path in sources.items() if path.is_file()])
    c.add_argument('output',type=Path)
    c.add_argument('--frames',required=True,help='one index, 0:30 (stop excluded), or 0,10,20 for stills')
    c.add_argument('--width',type=int,default=640)
    c.add_argument('--look',choices=('film','material','clay'),default='film',
                   help='original or workshop: diagnostic lighting or uniform clay in a disposable scene')
    c.add_argument('--samples',type=int,default=6)
    c.add_argument('--threads',type=int,default=3)
    c.add_argument('--device',choices=('CPU','METAL'),default='CPU')
    c.add_argument('--blender',help='path to Blender executable')
    c.add_argument('--shutter',type=float,default=0,help='0..180 degrees. City transform motion only')
    c.add_argument('--all-keys',action='store_true',help='solve all 500 transform poses for a city shutter control run')
    c.add_argument('--quick-keys',action='store_true',help='preview only: solve around selected poses, may differ from full motion keys')
    c.add_argument('--record-keys',action='store_true',help='store a fresh full city solve as tracks.json in the output folder')
    c.add_argument('--steam',action='store_true',help='city volumetric steam (slow)')
    c.add_argument('--wave-delay',type=int,default=0,help='relay: first ripple delay in frames after release (0..36)')
    c.add_argument('--blend',action='store_true',help='save one posed scene, single frame only')
    c.add_argument('--resume',action='store_true',help='continue matching intact frames in an interrupted job')
    a=c.add_mutually_exclusive_group()
    a.add_argument('--lock-camera',type=int,help='hold the optical rig at this frame')
    a.add_argument('--freeze-world',type=int,help='hold action at this frame, advance camera')
    opt=vars(c.parse_args())
    dest=opt.pop('output').resolve()
    guard(dest!=root and root not in dest.parents,'work outside the installed skill')
    resume=opt.pop('resume')
    if opt['look']!='film':
        guard(opt['stage'] in ('original','workshop') and not opt['blend'],
              'diagnostics are for original or workshop frame renders only')
    if opt['stage'] in ('original','workshop'):
        layout=json.loads((sources[opt['stage']].parent/'shot.json').read_text(encoding='utf8'))
        guard(type(layout['frames']) is int and 1<=layout['frames']<=10000,'shot.json requires integer frames, 1..10000')
        opt['length']=layout['frames']
    else:
        opt['length']={'city':390,'relay':150}[opt['stage']]
    keys=parseframes(opt.pop('frames'))
    b=blender(opt.pop('blender'))
    guard(not opt['blend'] or len(keys)==1,'a pose export uses one frame')
    guard(opt['width']%32==0 and 160<=opt['width']<=8192,'width must be a multiple of 32, 160..8192')
    guard(1<=opt['samples']<=8192 and 1<=opt['threads']<=256,'invalid sampling or thread count')
    guard(math.isfinite(opt['shutter']) and 0<=opt['shutter']<=180,'invalid shutter')
    guard(opt['stage']=='city' or not (opt['steam'] or opt['shutter']),'steam and transform shutter apply to city only')
    guard(0<=opt['wave_delay']<=36 and (opt['stage']=='relay' or opt['wave_delay']==0),'use --wave-delay 0..36 with relay')
    guard(not (opt['shutter'] and (opt['lock_camera'] is not None or opt['freeze_world'] is not None or opt['blend'])),'disable shutter for diagnostic or static pose')
    guard(not (opt['all_keys'] or opt['quick_keys'] or opt['record_keys']) or opt['shutter'],'key selection needs a nonzero city shutter')
    guard(not opt['quick_keys'] or not(opt['all_keys'] or opt['record_keys']),'quick and full key options conflict')
    if opt['quick_keys']:opt['selected']=keys
    guard(not (resume and opt['record_keys']),'record keys in a fresh job')
    guard(all(0<=k<opt['length'] for k in keys+[k for k in (opt['lock_camera'],opt['freeze_world']) if k is not None]),
          'frame outside scene')
    video= len(keys)>1 and keys[-1]-keys[0]+1==len(keys)
    if video:guard(shutil.which('ffmpeg') and shutil.which('ffprobe'),'ffmpeg and ffprobe are needed for MP4')
    job=dict(scene=opt,frames=keys,blender=sp.check_output([b,'--version'],text=True).splitlines()[0],
             code={p.name:sha(p) for p in sorted(kit.iterdir()) if p.suffix in ('.py','.json')})
    if opt['stage'] in ('original','workshop'):
        ground=root/'assets'/'ground.py'
        if ground.is_file():job['code']['ground.py']=sha(ground)
        stage=opt['stage']
        for file in sorted(sources[stage].parent.iterdir()):
            if file.is_file():job['code'][stage+'/'+file.name]=sha(file)
        for helper in ('lookdev.py','wet.py'):
            file=sources['original'].parent/helper
            if file.is_file():job['code']['original/'+helper]=sha(file)
    if opt['shutter'] and not (opt['all_keys'] or opt['record_keys'] or opt['quick_keys']):
        tracks=kit/'keys'/'tracks.json'
        job['code']['keys/tracks.json']=sha(tracks) if tracks.is_file() else None
    movie=dest/'proof.mp4'
    log=dest/'time.jsonl'
    if not resume:
        dest.mkdir()
        save(dest/'job.json',job)
    else:
        guard((dest/'job.json').is_file() and json.loads((dest/'job.json').read_text())==job,'settings or assets changed, use a new directory')
    guard(not os.path.lexists(movie) and not log.is_symlink(),'movie exists or journal unsafe, choose a new folder')
    def remaining():
        seen=set()
        if log.exists():
            for line in log.read_text().splitlines():
                row=json.loads(line)
                i=row['frame']
                guard(i in keys and i not in seen,'unexpected journal entry')
                f=dest/f'f{i:05d}.png'
                guard(not f.is_symlink() and f.is_file() and sha(f)==row['sha256'],'frame does not match journal')
                seen.add(i)
        todo=[i for i in keys if i not in seen]
        guard(all(not os.path.lexists(dest/f'f{i:05d}.png') for i in todo),'partial frame found. Keep for diagnosis and use a fresh range')
        return todo
    todo=remaining()
    if todo:
        settings=dict(opt)
        if opt['record_keys']:settings['cache_out']=str(dest/'tracks.json')
        data=json.dumps(dict(settings=settings,folder=str(dest),batch=todo))
        cmd=[b,'-b','--factory-startup','--disable-autoexec','-t',str(opt['threads']),
             '--python-exit-code','7','-P',str(kit/'shoot.py'),'--',data]
        sp.run(cmd,cwd=dest,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},check=True)
    guard(not remaining(),'incomplete render')
    if video:
        manifest=dest/'plan.json'
        plan={'fps':30,'shots':[dict(name=opt['stage'], first=keys[0],frames=len(keys),
                source='f%05d.png',journal='time.jsonl',key='elapsed_frame_s')]}
        if not manifest.exists():save(manifest,plan)
        guard(json.loads(manifest.read_text())==plan,'manifest changed')
        sp.run([sys.executable,'-B',str(root/'scripts/shots.py'),str(manifest),'--proof',str(movie),
                '--threads',str(opt['threads']),'--size',str(opt['width'])+'x'+str(opt['width']*9//16)],check=True)
        print(movie)
    print('ok',len(keys),'frames',dest)

if __name__=='__main__':
    try:main()
    except (KeyError, ValueError, OSError, sp.SubprocessError) as e:sys.exit('render: '+str(e))
