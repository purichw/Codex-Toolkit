"""Morning Run. Compose a rendered 3D foreground over a locked-camera valley.

Needs Python 3, numpy, OpenCV and FFmpeg. Each plate holds the rendered
colour, depth and material IDs of exactly one camera. Rebuild the valley
if the lens, position or scale changes. Never move the flat plate.
"""
from pathlib import Path
from math import sin, cos, pi, exp
import sys, json, hashlib, subprocess as sp
import numpy as np
import cv2 as cv

cv.setNumThreads(2)
if len(sys.argv)<4:
    raise SystemExit('use: python3 -B morning.py land foreground output [preview frame numbers...]')
land=Path(sys.argv[1])
fg=Path(sys.argv[2])
out=Path(sys.argv[3])
rows=[json.loads(r) for r in (fg/'time.jsonl').read_text().splitlines()]
records={r['frame']:r for r in rows}
if not rows or len(records)!=len(rows):
    raise ValueError('missing or duplicate source poses')
camera=rows[0]['camera']
if not all(r['frame']==r['world_frame']==r['camera_frame'] and r['camera']==camera for r in rows):
    raise ValueError('expected a locked camera and matching poses')
eye,theta,psi=camera[:3],pi/2-camera[3],camera[5]
if not np.allclose(camera[:7],[7.4,-12.25,3.48,1.39616764,0,.34916422,36],atol=1.e-5,rtol=0):
    raise ValueError('unexpected camera, rerender the plate')
if land.suffix:raise ValueError('supply a base name without extension')
if out.resolve().is_relative_to(Path(__file__).resolve().parents[2]):
    raise ValueError('output belongs outside the source folder')
base=cv.imread(str(land.with_suffix('.ppm')))
if base is None or base.shape!=(864,1536,3):
    raise ValueError('render the background at scale 2')
depth=np.fromfile(land.with_suffix('.z'),dtype=np.float32).reshape(base.shape[:2])
ids=np.fromfile(land.with_suffix('.id'),dtype=np.uint8).reshape(depth.shape)
stacks=np.loadtxt(land.with_suffix('.txt'),ndmin=2)
keyframes=list(map(int,sys.argv[4:])) or list(range(60))
if min(keyframes)<0 or max(keyframes)>59 or len(set(keyframes))!=len(keyframes):
    raise ValueError('preview frames must be unique and between 0 and 59')
if set(keyframes)-set(records):
    raise ValueError('requested frames are missing from the foreground')
out.mkdir()
C,S=cos(theta),sin(theta)
def ease(a,b,x):
    u=np.clip((x-a)/(b-a),0.,1.)
    return u*u*(3-2*u)

def project(p):
    x,y,z=p
    depth=y*C-z*S
    return (round(768+1536*x/depth), round(432-1536*(z*C+y*S)/depth))

def bird(im,t,index):
    # Two articulated wings. Wrist motion trails the shoulders.
    if t<0:return
    i=index
    body=np.array([-6.35+t*(15.85+.90*i)+.73*sin(3*t+2*i),37+2.25*i+4.1*t,
                   -11.92+2.7*t+1.75*sin(t*1.92)+.26*i+.35*cos(3*t+i)])
    phase=2*pi*t*(3.45+.13*i)+1.23*i
    flap=1-ease(.87,1.31,t+.065*i)*.84
    bank=.31*sin(4.1*t+.93*i)
    body[2]-=.031*flap*sin(phase)
    forward=np.array((.914,.35,.207))
    wing=np.cross(forward,[0,0,1])
    wing/=np.linalg.norm(wing)
    up=np.cross(wing,forward)
    lateral=wing*cos(bank)+up*sin(bank)
    normal=up*cos(bank)-wing*sin(bank)
    def point(f,w,z):
        return project(body+forward*f+lateral*w+normal*z)
    def poly(vertices,col):
        cv.fillConvexPoly(im,np.asarray(vertices,np.int32),col,cv.LINE_AA)
    color=(47+i*4,39+i*4,34+i*4)
    for side in (-1,1):
        elbow=.24*flap*sin(phase)+.084
        wrist=elbow+.195*flap*sin(phase-.78)+.016
        tip=wrist+.176*flap*sin(phase-1.45)+.028
        width=side*(.62-.114*abs(flap*sin(phase)))
        e1=point(.123,side*.255,elbow)
        e2=point(-.102,side*.217,elbow-.012)
        w1=point(.045,width*.71,wrist)
        w2=point(-.124,width*.71,wrist-.02)
        poly([point(.13,0,0),e1,e2,point(-.084,0,-.01)],color)
        poly([e1,w1,w2,e2],color)
        poly([w1,point(-.102,width,tip),point(-.184,width*.92,tip-.035),w2],color)
    poly([point(.297,0,.028),point(.082,0,.063),point(-.193,0,-.007),
          point(-.017,0,-.077),point(.179,0,-.041)],color)
    poly([point(-.123,0,.014),point(-.33,.103,.009),point(-.301,-.104,-.016)],color)

# Water reflection and haze vary in world coordinates from the depth buffer.
wy,wx=np.nonzero(ids==1)
vz=(216-(wy+.5)*.5)/768
WZ=depth[wy,wx]
WX=WZ*((wx+.5)*.5-384)/768
WY=WZ*(C+vz*S)
sun=np.exp(-(((wx*.5-384)/768-.225)/.094)**2)
hy,hx=np.nonzero(ids>=2)
cue=ids[hy,hx].astype('float32')
cue=np.where(cue%5==1,-9.,cue-3)
fy,fx=np.mgrid[:216,:384].astype(np.float32)
sd=depth[::4,::4]
fogfactor=(ease(710,1460,sd)*ease(3800,2400,sd)*np.exp(-((fy-124)/31)**2)).astype(np.float32)
fx=(fx-192)*sd/384
fy=(fy-108)*sd/384

def distant(k):
    t=k/30.
    img=base.copy()
    sparkle=.5*np.sin(WY*1.32+WX*.58+6.5*t)+.38*np.sin(WX*2.66-WY*.23+4.1*t)
    sparkle+=.22*np.sin(3.88*WY+2.23*WX-3.81*t)
    light=(33*sun+7)*sparkle+sun*42*ease(.66,1.,sparkle)
    img[wy,wx]=np.clip(img[wy,wx]+light[:,None],0,255)
    # Occluded windows never leak through a tree or neighbouring roof.
    fire=np.zeros_like(depth)
    fire[hy,hx]=ease(cue,cue+5.1,k)*185.
    fire+=cv.GaussianBlur(fire,(19,19),3.2)*2.41
    for index,(x,y,d) in enumerate(stacks):
        if not(0<x<768 and 0<y<432):continue
        if depth[int(2*y),int(2*x)]<d-7:continue
        for j in range(15):
            age=((j/15.+k*.0093+index*.32)%1)
            u=x-18*age**1.6+1.5*sin(t*1.1+age*7+index)*age
            v=y-age*(16+index%4*2)
            cv.circle(fire,(round(2*u),round(2*v)),int(1+age*6),float(20*(1-age)), -1)
    fire=cv.GaussianBlur(fire,(5,5),.84)
    img=cv.add(img,np.clip(fire[:,:,None]*np.array([.45,.85,1.23],np.float32),0,255).astype('uint8'))
    for index,start in enumerate((7,12,16,20,25)):
        bird(img,(k-start)/30,index)
    rgb=cv.resize(img,(768,432),interpolation=cv.INTER_AREA).astype('float32')
    fog=(np.sin(.028*fx+.05*fy+t*.31)+np.cos(.074*fy-.039*fx-.52*t))
    rgb+=cv.resize(fog*5.5*fogfactor,(768,432),interpolation=cv.INTER_LINEAR)[:,:,None]
    return cv.GaussianBlur(rgb,(5,5),.54)
# Intersect camera rays with the tapered smoked-glass panels in cabin space.
# The glazed edge and specular horizon move with the actual chassis and tilt.
def glazing(rgb,k):
    params=records[k]['channels']
    angle=params['tilt']
    sx,cz=sin(angle),cos(angle)
    span=params['centre_x']
    c0=np.array([eye[0]-span,eye[1],eye[2]-params['centre_z']])
    x0=round(229+50.6*span+1.09*span**2)
    box=(slice(86,315),slice(x0-111,x0+111))
    sy,px=np.mgrid[box].astype(np.float32)
    u=(px-383.5)/768
    v=(215.5-sy)/768
    a=u*cos(psi)-(C+v*S)*sin(psi)
    b=u*sin(psi)+(C+v*S)*cos(psi)
    d=v*C-S
    dx=cz*a-sx*d
    dz=sx*a+cz*d
    ex=cz*c0[0]-sx*c0[2]
    ez=sx*c0[0]+cz*c0[2]
    rgb0=rgb[box]
    for side in [False,True]:
        taper=(.075 if side else .058)/1.258
        ray_dot=(dx if side else -b)+dz*taper
        size=(1.15 if side else .978)-.371*taper
        hit=(size-(ex if side else -c0[1])-ez*taper)/np.minimum(-.0001,ray_dot)
        x=ex+dx*hit
        y=c0[1]+b*hit
        z=ez+dz*hit
        geom=(hit>0)&(hit<20)&(z>-.35)&(z<.847)
        if side:
            edge=ease(.682,.621,np.abs(y))
        else:
            edge=ease(.837,.781,np.abs(x)+.055*z)*ease(.023,.062,np.abs(x))
        weight=geom*edge*ease(-.35,-.311,z)*ease(.845,.794,z)
        weight*=ease(110,72,rgb0[:,:,1])*ease(-2,11,rgb0[:,:,0]-rgb0[:,:,2])
        rx=dx-(2 if side else 0)*ray_dot/(1+taper*taper)
        ry=b+(0 if side else 2)*ray_dot/(1+taper*taper)
        rz=dz-2*taper*ray_dot/(1+taper*taper)
        hv=cz*rz-sx*rx
        az=np.arctan2(ry,rx*cz+rz*sx)
        contour=-.176+.025*np.sin(16*az)+.014*np.sin(68*az)+.008*np.sin(172*az)
        fresnel=ease(1.,.11,-ray_dot)*.55+.46
        shine=(9+56*ease(-.011,.031,hv-contour))*fresnel
        shine+=25*np.exp(-((az+.89)/.080)**2)+18*np.exp(-((az+1.26)/.037)**2)
        rgb0+=(weight*shine)[:,:,None]*np.array([1.1,.92,.66],np.float32)

def load(k):
    p=fg/f'f{k:05d}.png'
    if hashlib.sha256(p.read_bytes()).hexdigest()!=records[k]['sha256']:
        raise ValueError('different source frame')
    a=cv.imread(str(p),cv.IMREAD_UNCHANGED)
    if a.shape!=(432,768,4):
        raise ValueError('expected full Cycles RGBA frames')
    return a

def render(k):
    sky=distant(k)
    rgba=load(k)
    # Restrained temporal filtering where the rendered material barely changes.
    ref=rgba.astype('float32')
    blended=ref.copy()
    for j in (k-1,k+1):
        if j not in records:continue
        delta=load(j).astype('float32')-ref
        weight=ease(21.,3.,np.max(np.abs(delta),axis=2))
        blended+=(.285*weight)[:,:,None]*delta
    a=blended[:,:,3:4]/255
    face=blended[:,:,:3].copy()
    glazing(face,k)
    layer=face*a+sky*(1-a)
    # Smooth the very thin lines outside the station without blurring the wall.
    far=layer[35:152,293:]
    narrow=cv.GaussianBlur(far,(5,5),.65)
    fall=ease(288,327,np.arange(293,768))*1.
    cross=ease(37.,56.,np.arange(35,152))*ease(152.,139.,np.arange(35,152))
    far+=((cross[:,None]*fall[None,:])[:,:,None]*(narrow-far)).astype(np.float32)
    highlights=np.maximum(layer-169,0)
    layer+=.35*cv.GaussianBlur(highlights,(15,15),3.2)+.2*cv.GaussianBlur(highlights,(37,37),11)
    layer=cv.GaussianBlur(layer,(3,3),.52)
    layer=(layer-106.)*1.092+101.
    layer=layer*np.array([.95,.988,1.022],np.float32)+np.array([6.9,2.4,-1.],np.float32)
    excess=np.maximum(0,layer-215)
    layer+=40*(1-np.exp(-excess/40))-excess
    return np.clip(layer+.5,0,255).astype(np.uint8)

if keyframes==list(range(60)):
    encode=['ffmpeg','-nostdin','-loglevel','error','-xerror','-n','-filter_threads','1',
            '-f','rawvideo','-pixel_format','bgr24','-video_size','768x432','-framerate','30','-i','-',
            '-an','-vf','scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-colorspace','bt709',
            '-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','3',
            '-preset','slow','-crf','13','-movflags','+faststart',str(out/'Dawn.mp4')]
    with sp.Popen(encode,stdin=sp.PIPE) as proc:
        for k in keyframes:proc.stdin.write(render(k).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('encode failed')
else:
    for k in keyframes:
        if not cv.imwrite(str(out/f'f{k:05d}.png'),render(k)):
            raise OSError('failed to write preview')
print(len(keyframes),'frames',out)
