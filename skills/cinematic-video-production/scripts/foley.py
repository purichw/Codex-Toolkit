#!/usr/bin/env python3
"""A short, original sound-effects pass from a shot event list. No sampled audio.
Render to a new PCM WAV. Mux only into a silent clip using a new MP4 path.
"""
from array import array
import argparse, json, math, os, random, subprocess as sp, sys, wave
from fractions import Fraction
from pathlib import Path

HZ=48000
# high-pass, low-pass, attack and release fractions, impact damping
SHAPES={'air':(76,1850,.37,.54,0),'drive':(42,326,.31,.34,0),
        'water':(105,1280,.055,.67,2.3),'fold':(290,3020,.39,.54,.68),
        'catch':(235,7200,.009,.82,9.2)}
def check(ok,why):
    if not ok:raise ValueError(why)
def fresh(p,ext):
    check(p.suffix.lower()==ext and not os.path.lexists(p) and p.parent.is_dir(),
          'need a fresh '+ext+' in an existing work directory')
    check(Path(__file__).resolve().parents[1] not in p.resolve().parents,'use a work folder outside the skill')

def effect(kind,n,rng):
    lo,hi,attack,release,damp=SHAPES[kind]
    low=1-math.exp(-math.tau*lo/HZ)
    high=1-math.exp(-math.tau*hi*rng.uniform(.83,1.14)/HZ)
    a=b=c=env=0.
    result=array('f')
    for i in range(n):
        u=i/(n-1)
        h=min(1.,u/attack,(1-u)/release)
        h=h*h*(3-2*h)*math.exp(-u*damp)
        if kind=='water':
            if rng.random()<.00071:env+=1.8
            env*=.9984
            h*=.4+env
        elif kind=='drive':
            h*=.53+.47*abs(math.sin(30*u+9*u*u))
        elif kind=='fold':
            h*=.75+.20*math.cos(61*u)+.16*math.cos(87*u*u)
        r=rng.uniform(-1.,1.)
        a+=low*(r-a);b+=high*(r-b);c+=high*((b-a)-c)
        result.append(c*h)
    # Short, inharmonic impulse responses. Each is a material, never a pitch track.
    def ping(at,hz,seconds,level,bend=0.):
        a=round(HZ*at)
        for j in range(max(0,min(n-a,round(seconds*6*HZ)))):
            t=j/HZ
            env=level*(1-math.exp(-t/.00072))*math.exp(-t/seconds)
            result[a+j]+=env*math.sin(math.tau*hz*t*(1+bend*t))*min(1,(n-a-j)/64.)
    if kind=='catch':
        for f,d,v in [(483,.013,.22),(1165,.024,.31),(3163,.034,.26),(5872,.017,.13)]:
            ping(.0005,f*rng.uniform(.86,1.14),d,v)
            ping(.021,f*1.036,d*.7,v*.34)
    elif kind=='water':
        for j in range(12):
            t=.006+(n/HZ)*.61*((j+rng.random()*.75)/12.)**1.38
            ping(t,rng.uniform(216,824),rng.uniform(.006,.015),
                 .18*math.exp(-t*3.74)*rng.uniform(.39,1),rng.uniform(.66,3.9))
    elif kind=='drive':
        for j in range(17):
            x=(j+.63)/18
            for f,scale in ((523,.021),(1953,.012),(3457,.006)):
                ping((n/HZ)*(.79*x+.21*x*x),f*rng.uniform(.94,1.06),.008,scale*math.sin(math.pi*x))
    return result

def render(spec,output):
    rate=Fraction(str(spec['fps']))
    frames=spec['frames']
    check(rate>0 and type(frames) is int and 0<frames/rate<=180,'use a shot of at most 180 seconds')
    sample=lambda t:round(Fraction(str(t))*HZ/rate)
    n=sample(frames)
    l,r=array('f',[0.])*n,array('f',[0.])*n
    used=set()
    for event in spec['events']:
        name,kind=event['name'],event['kind']
        check(isinstance(name,str) and name.strip() and name not in used and kind in SHAPES,'need unique event names and known effects')
        used.add(name)
        start=sample(event['frame'])
        length=sample(Fraction(str(event['frame']))+Fraction(str(event['length'])))-start
        db=float(event['db']);pan=float(event.get('pan',0))
        check(start>=0 and length>=32 and start+length<=n and -96<=db<=0 and -1<=pan<=1,'bad range, level or pan for '+name)
        # Isolate each random stream, so moving one event preserves the others.
        sound=effect(kind,length,random.Random(str(spec.get('seed',71))+'|'+name))
        vol=(10**(db/20))/max(1e-8,max(map(abs,sound)))
        for offset,gain,p in [(0,1,pan),(.011,.137,-.74*pan-.13),(.027,.085,.54*pan+.24),(.049,.046,-.31*pan)]:
            m=start+round(offset*HZ)
            left,right=(vol*gain*math.sqrt(.5*(1+a)) for a in (-p,p))
            for j in range(min(length,n-m)):
                l[m+j]+=sound[j]*left;r[m+j]+=sound[j]*right
    peak=max(max(map(abs,l)),max(map(abs,r)))
    check(peak>0,'empty effects')
    trim_db=float(spec.get('trim_db',0))
    check(-60<=trim_db<=18,'trim_db must be between -60 and +18')
    gain=min(10**(trim_db/20),.83/peak)
    out=array('h')
    for i,(a,b) in enumerate(zip(l,r)):
        v=32767*gain*min(1.,i/240,(n-i-1)/480)
        out.append(round(v*a));out.append(round(v*b))
    if sys.byteorder=='big':out.byteswap()
    with output.open('xb') as f, wave.open(f,'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(HZ);w.writeframes(out.tobytes())
    print(len(used),'cues,',n,'samples per channel, gain',round(gain,5),output)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cues',type=Path);p.add_argument('wav',type=Path)
    p.add_argument('--video',type=Path);p.add_argument('--mux',type=Path)
    a=p.parse_args()
    fresh(a.wav,'.wav')
    spec=json.loads(a.cues.read_text(encoding='utf8'))
    check(bool(a.video)==bool(a.mux),'provide --video and --mux together')
    if a.video:
        fresh(a.mux,'.mp4')
        video=a.video.resolve(strict=True)
        check(video.is_file() and video.suffix.lower()=='.mp4','provide silent MP4')
        streams=json.loads(sp.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-show_streams','-of','json',str(video)]))['streams']
        check(len(streams)==1 and streams[0]['codec_type']=='video','refusing to drop existing audio or extra tracks')
        v=streams[0]
        fps=Fraction(str(spec['fps']))
        check(fps==Fraction(v['avg_frame_rate'])==Fraction(v['r_frame_rate']) and Fraction(v['start_time'])==0 and
              int(v['nb_frames'])==spec['frames'] and abs(int(v['duration_ts'])*Fraction(v['time_base'])-spec['frames']/fps)<Fraction(v['time_base']),
              'CFR movie must match cues in rate, duration and frames and start at 0')
    render(spec,a.wav)
    if a.video:
        sp.run(['ffmpeg','-nostdin','-xerror','-v','error','-n','-protocol_whitelist','file','-i',str(video),
                '-i',str(a.wav.resolve()),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k',
                '-movie_timescale',str(math.lcm(1000,fps.numerator)),'-movflags','+faststart',str(a.mux.resolve())],check=True)
        print(a.mux)
if __name__=='__main__':
    try:main()
    except (ArithmeticError,KeyError,ValueError,TypeError,OSError,sp.SubprocessError) as e:sys.exit('foley: '+str(e))
