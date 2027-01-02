import pace
"""Cycles shutter for the flying camera. The two locked tests do not use it.
Assign actions ONLY to moving transforms, in Blender's factory session.
The surface solver, lights, scatter and changing topology use centre samples.
"""
from studio import *
from collision import axis
import hashlib,json
from pathlib import Path

def signature():
    kit=Path(__file__).resolve().parent
    files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(kit.iterdir())
           if p.suffix in ('.py','.json') and p.name not in ('relay.py','shoot.py')}
    return dict(files=files,engine=bpy.app.version_string,build=bpy.app.build_hash.decode())

def install(s,cam,coffee,city,portal,angle,frames=None,full=False,cache_out=None):
    assert portal and 0<angle<=180
    render=s.render
    render.use_motion_blur=True
    render.motion_blur_shutter=angle/360.
    if hasattr(render,'motion_blur_position'):render.motion_blur_position='CENTER'
    road=city.road
    drive=[cam,*road.cars]
    axles=set([o for group in city.garden.rims for o,_ in group]+[o for o,i in road.trucks]) if city.garden.swept else set()
    scenery=[city.jetty,road.root,coffee.drop,city.arrival.sled,city.arrival.valve]
    scenery.extend(foot for foot,*_ in city.houses)
    scenery.extend(o for o,*_ in city.garden.fleet)
    close=[*portal.lattice]
    swings=[o for o,curve,d in portal.cabin.straps] if portal.cabin else []
    for pts,r,bead,marks in portal.rain:
        close.append(bead)
        close.extend(m for u,m in marks if u>.59)
    filters=[*city.arrival.blinds]
    transforms={}
    # Each frame includes the analytical centre pose. The faster and closer
    # the camera, the more intermediate poses we evaluate. The last 12 frames
    # need tight matching between the accelerating carriage and its camera.
    times=list(range(-1,391))
    times += [k/2 for k in range(332*2,390*2) if k%2]
    times += [k/4 for k in range(365*4,390*4) if k%2]
    # A centred shutter <=180 degrees spans at most ±0.25 frame.
    # Preserve both neighbours and every fractional sample in that interval.
    # Use the entire requested set even when resuming to keep action keys stable.
    if frames is not None:
        centres=set(frames)
        times=[t for t in times if any(abs(t-i)<=1 and i in centres
                   for i in (math.floor(t)-1,math.floor(t),math.ceil(t),math.ceil(t)+1))]
    def sample(o,frame,*keys):
        for key in keys:
            curve=transforms.setdefault((o,key),[])
            data=tuple(getattr(o,key))
            if key=='rotation_euler' and curve and o not in axles:
                previous=curve[-1][1]
                data=tuple(a+math.remainder(b-a,tau) for a,b in zip(previous,data))
            curve.append((frame,data))
    baked=Path(__file__).resolve().parent/'keys'/'tracks.json'
    active=False
    if frames is None and not full and not cache_out and baked.is_file():
        d=json.loads(baked.read_text(encoding='utf8'))
        if d['signature']==signature():
            for name,path,curve in d['tracks']:
                if path not in ('location','rotation_euler','scale'):raise ValueError(path)
                transforms[bpy.data.objects[name],path]=curve
            active=True
            # Match the terminal state of the live solve before key insertion.
            pace.now=390
            city.set(pace.shop(390));portal.set(pace.shop(390))
            x,y,z,_=axis(pace.fluid(390))
            coffee.drop.location=(x,y,z)
        else:
            print('City setup changed, computing all transform samples.',flush=True)
    for t in ([] if active else sorted(times)):
        pace.now=t
        city.set(pace.shop(t));portal.set(pace.shop(t))
        for obj in drive:sample(obj,t,'location','rotation_euler')
        for obj in swings:sample(obj,t,'rotation_euler')
        for obj in sorted(axles,key=lambda item:item.name):sample(obj,t,'rotation_euler')
        if t>=230:
            for obj in close:sample(obj,t,'location','rotation_euler','scale')
        if int(t)!=t:continue
        x,y,z,r=axis(pace.fluid(t))
        coffee.drop.location=(x,y,z)
        for obj in scenery:sample(obj,t,'location','rotation_euler')
        for obj in filters:sample(obj,t,'rotation_euler')
    if cache_out:
        assert not active and frames is None
        rows=[(o.name,key,seq) for (o,key),seq in transforms.items()
              if not all(q[1]==seq[0][1] for q in seq)]
        with Path(cache_out).open('x',encoding='utf8') as file:
            json.dump(dict(signature=signature(),tracks=rows),file,separators=(',',':'),allow_nan=False)
            file.write('\n')
    edit=bpy.context.preferences.edit
    key='keyframe_new_interpolation_type'
    old=getattr(edit,key,None)
    if old is not None:setattr(edit,key,'LINEAR')
    inserted=0
    for (obj,path),curve in transforms.items():
        if all(q[1]==curve[0][1] for q in curve):continue
        # Avoid Bezier overshoots close to the window and at a braking stop.
        if hasattr(obj,'cycles') and hasattr(obj.cycles,'motion_steps'):
            obj.cycles.motion_steps=2
        for time,values in curve:
            setattr(obj,path,values)
            obj.keyframe_insert(data_path=path,frame=float(time))
            inserted+=1
    if old is not None:setattr(edit,key,old)
    assert inserted>0 and len(times)>=3
    s.frame_set(0)
    pace.now=0.
    print('SHUTTER',angle,len(times),inserted,'cached' if active else 'live',flush=True)
    return dict(shutter_angle=angle,transform_keys=inserted,trajectory_steps=len(times))
