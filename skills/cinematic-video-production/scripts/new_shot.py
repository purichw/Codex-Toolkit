#!/usr/bin/env python3
"""Set up one private working copy of a stage. Does not copy film assets or install anything."""
from pathlib import Path
import argparse, hashlib, json, os, sys

ROOT=Path(__file__).resolve().parents[1]

def files(stage):
    names=['scripts/shots.py','scripts/verify_cut.py','scripts/foley.py','scripts/inspect_frames.py']
    if stage=='valley':
        names.append('assets/ground.py')
        names.extend('assets/valley/'+name for name in (
            'film.mm','scene.metal','surfaces.metal','optic.metal','model.py',
            'life.py','settlement.py','weathering.py','render.py'))
    elif stage=='ocean':
        names.extend('assets/ocean/'+p.name for p in (ROOT/'assets/ocean').iterdir()
                     if p.suffix in {'.cpp','.hpp','.inc','.py'})
    else:
        names.append('scripts/render.py')
        kit='assets/miniatures/'
        if stage=='city':
            names.extend(kit+p.name for p in (ROOT/kit).iterdir() if
                         p.suffix in {'.py','.json'} and p.name!='relay.py')
            names.append(kit+'keys/tracks.json')
        else:
            names.extend([kit+'studio.py',kit+'shoot.py'])
            if stage in ('original','workshop','alpine'):
                names.extend([f'assets/{stage}/shot.py',f'assets/{stage}/shot.json',
                              'assets/original/lookdev.py','assets/original/wet.py','assets/ground.py'])
                if stage in ('original','alpine'):
                    names.append('assets/original/span.py')
                if stage=='alpine':
                    names.extend(['assets/alpine/escarpment.py','assets/alpine/valley.cpp','assets/alpine/morning.py','assets/alpine/contact.py'])
                if stage=='workshop':
                    names.extend(['assets/workshop/hillside.py','assets/workshop/traces.py'])
            else:
                names.extend([kit+'instrument.py',kit+'relay.py','assets/dawn-cues.json'])
    return sorted(names)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,help='new folder in your film project, outside the skill')
    p.add_argument('--stage',choices=('original','city','relay','ocean','valley','workshop','alpine'),default='original')
    a=p.parse_args()
    dest=a.folder.expanduser()
    if os.path.lexists(dest):raise ValueError('choose a new folder')
    dest=dest.resolve()
    if not dest.parent.is_dir() or ROOT==dest or ROOT in dest.parents:
        raise ValueError('choose a new child of an existing work directory outside the skill')
    source=dest/'source'
    blobs={}
    mapped={}
    for name in files(a.stage):
        entry=ROOT/name
        if not entry.is_file() or entry.is_symlink() or ROOT not in entry.resolve().parents:
            raise ValueError('missing or invalid source '+name)
        # The alpine example uses the existing original-stage Cycles runner.
        # Keep terrain and optical passes separate from its resumable frame cache.
        key=name
        if a.stage=='alpine' and name in ('assets/alpine/shot.py','assets/alpine/shot.json','assets/alpine/escarpment.py'):
            key='assets/original/'+entry.name
            mapped[key]=name
        if key in blobs:raise ValueError('collision in working copy '+key)
        blobs[key]=entry.read_bytes()
    dest.mkdir()
    for name,data in blobs.items():
        out=source/name
        out.parent.mkdir(exist_ok=True,parents=True)
        with out.open('xb') as fp:fp.write(data)
    with (dest/'origin.json').open('x',encoding='utf8') as f:
        info={'stage':a.stage,'baseline_sha256':{k:hashlib.sha256(v).hexdigest()
                  for k,v in blobs.items()}}
        if mapped:info['copied_from']=mapped
        json.dump(info,f,indent=2)
    print('Created',a.stage,'in',dest,'with',len(blobs),'source files')
    print('Run inside the new folder. Keep outputs next to source, outside it.')
    if a.stage=='valley':
        print('python3 -B source/assets/valley/render.py proof --frames 115,185,290 --width 960 --samples 6')
    elif a.stage=='alpine':
        print('Foreground check: python3 -B source/scripts/render.py original poses --width 768 --frames 0,28,59 --samples 4 --threads 4')
        print('This makes a transparent foreground only. For the complete film follow',ROOT/'references/alpine.md')
    elif a.stage=='ocean':
        print('python3 -B source/assets/ocean/render.py proof --width 320 --start 35 --frames 12 --threads 2 --view lock')
    else:
        poses={'original':'0,68,149','relay':'18,49,110','city':'50,229,365','workshop':'0,26,44'}[a.stage]
        print('python3 -B source/scripts/render.py',a.stage,'proof --width 320 --frames',poses,'--samples 3 --threads 2')

if __name__=='__main__':
    try:main()
    except (ValueError,OSError) as exc:sys.exit('new_shot: '+str(exc))
