import os, math, struct, time
import numpy as np,cv2
from math import pi, tau,cos,sin,sqrt
V=[]; I=[]; nv=0
rng=np.random.default_rng(701)
def mesh(p,n,idx,m=0,g=0,seed=0,extra=(0,0,0)):
 global nv
 p=np.asarray(p,dtype=np.float32).reshape(-1,3)
 v=np.empty((len(p),12),np.float32)
 v[:,:3]=p; v[:,3:6]=np.asarray(n).reshape(-1,3)
 v[:,6]=m;v[:,7]=seed;v[:,8]=g;v[:,9:]=extra
 idx=np.asarray(idx,np.uint32).reshape(-1)+nv
 V.append(v);I.append(idx);nv+=len(p)
def grid(nx,ny):
 idx=np.arange(nx*ny,dtype=np.uint32).reshape(ny,nx)[:-1,:-1].reshape(-1,1)
 return idx+np.array([0,1,nx,1,1+nx,nx],np.uint32)
O=np.array([0.,0.,0.]); Z=np.array([0.,0.,1.]); X=np.array([1.,0.,0.]); Y=np.array([0.,1.,0.])
def rad(a):return X*cos(a)+Y*sin(a)
def lathe(path,m,mid=O,g=0,s=96,start=0,span=tau,seed=0,extra=(0,0,0)):
 a=np.linspace(start,start+span,s+1); r=np.stack((np.cos(a),np.sin(a),a*0),1)
 path=np.array(path)
 h=path[:,0];w=path[:,1];dz=np.diff(h);dr=np.diff(w);l=np.hypot(dz,dr)
 nr=dz/l;nz=-dr/l
 p=mid+Z*h[:,None,None]+r*w[:,None,None]
 n=nr[:,None,None]*r+nz[:,None,None]*Z
 p=np.stack([p[:-1],p[1:]],1)
 i=grid(s+1,2).ravel()[None,:]+np.arange(len(n))[:,None]*((s+1)*2)
 mesh(p,np.repeat(n[:,None,:,:],2,axis=1),i,m,g,seed,extra)
def band(z,r,t,m=1,mid=O,g=0,s=96,bev=.04,seed=0,extra=(0,0,0),inside=0):
 b=min(bev,t*.32,(r-inside)*.25)
 lathe([(z,inside),(z,r-b),(z+b,r),(z+t-b,r),(z+t,r-b),(z+t,inside),(z,inside)],m,mid,g,s,seed=seed,extra=extra)
def box(mid,x,y,z,m=0,g=0,seed=0,extra=(0,0,0)):
 a=np.array([x,y,z])*.5; dirs=np.eye(3);pts=[];norm=[];ids=[]
 for i in range(3):
  for f in (-1,1):
   l=len(pts);pts.extend([mid+f*a[i]+j*a[(i+1)%3]+k*a[(i+2)%3] for j,k in ((-1,-1),(1,-1),(1,1),(-1,1))])
   norm.extend([f*a[i]/np.linalg.norm(a[i])]*4);ids.extend([l,l+1,l+2,l,l+2,l+3])
 mesh(pts,norm,ids,m,g,seed,extra)
def beam(a,b,r,m=1,g=0,seed=0):
 d=b-a; s=np.cross(d,Y if abs(d[2])>.8*np.linalg.norm(d) else Z);s=s/np.linalg.norm(s);h=np.cross(d,s);h/=np.linalg.norm(h)
 box((a+b)/2,s*r,h*r,d,m,g,seed)
def crown(z,r,t,mid=O,s=96):
 band(z,r,t,0,mid,s=s,bev=.08)
 for b in [z-.05,z+t-.10]:band(b,r+.10,.15,1,mid,s=s)
def turret(x,y,base,r,h,s=24):
 c=X*x+Y*y+Z*base
 lathe([(-12,r*1.6),(0,r*1.35),(h*.56,r),(h,r),(h,0)],0,c,s=s)
 for t in [.12,.7,.9]:band(t*h,1.16*r,.23,1,c,s=s)
 band(.72*h,1.03*r,.18*h,6,c,s=s,seed=r)
 for i in range(10):
  a=tau*i/10; box(c+rad(a)*r+Z*h*.806,rad(a)*.21*r,rad(a+1.57)*r*.32,Z*h*.21,0)
 band(.94*h,r*1.22,.09*h,3,c,s=s)
 lathe([(h,r*1.2),(h+.15*r,1.2*r),(h+.55*r,.87*r),(h+.84*r,.51*r),(h+1.37*r,.1*r),(h+2.17*r,.053*r),(h+2.27*r,0)],2,c,s=s)
 band(h+1.19*r,r*.17,.21*r,1,c,s=12)
 band(h+2.08*r,r*.086,.25*r,7,c,s=8)
def facade(z,z1,r,num,w,mid=O,glass=6):
 for j in range(num):
  a=tau*j/num; u=rad(a);v=rad(a+pi/2); c=mid+r*u; w2=w*.5; h=z1-z
  box(c+Z*(z+h*.5),.15*u,v*w,Z*h,glass,seed=j)
  box(c+Z*(z+h*.5)+u*.099,.07*u,v*.057,Z*h,1)
  for d in [-1.,1.]:
   box(c+Z*(z+(h-w2)*.5)+v*(w2+.09)*d,.55*u,v*.35,Z*(h-w2),4)
   box(c+Z*(z+h-w2-.07)+v*(w2+.09)*d,.67*u,v*.49,Z*.19,1)
  for k in range(10):
   th=pi*(k+.5)/10; cc=cos(th);ss=sin(th)
   edge=(v*cc+Z*ss);out=w2/max(ss,abs(cc))
   l=out-w2+.18
   box(c+Z*(z1-w2)+edge*(w2+l*.5),.49*u,(v*ss-Z*cc)*(out*.33),edge*l,0 if k not in [4,5] else 1)
def mainTower():
 lathe([(-5,20),(13,18),(16,17.6),(17,15.2),(19,14.6),(20,13.9),(23,13.3),(25,12),(26,11.96),(33.8,11.96),(34,10.9),(34,0)],0)
 crown(13.8,19.2,1);crown(17.6,17.8,.9);crown(23.15,15.3,.95); crown(31.8,12.7,.66)
 for h,r in [(16.8,17.1),(19,15),(22.55,14.2),(25.27,12.4),(31.29,12.4),(33.23,12.21),(33.8,12.33)]:
  band(h,r,.22,3);band(h+.19,r+.03,.102,7)
 for i in range(24):
  a=tau*i/24; d=rad(a);v=rad(a+pi/2)
  box(d*16.8+Z*12.5,d*2.66,v*1.18,Z*8,0)
  box(d*16.8+Z*12.6+d*1.39,d*.18,v*.15,Z*8,7)
  beam(d*16.7+Z*18,d*12+Z*26,1.08,4)
  beam(d*16.95+Z*18.62,d*12.44+Z*26.33,.18,1)
  box(d*14.67+Z*21.4,d*.39,v*1.02,Z*3.57,0)
  box(d*12.05+Z*28.5,d*.84,v*.75,Z*6.1,0)
  for hh in [25.5,30.86]:box(d*12.15+Z*hh,d*1.04,v*1.05,Z*.43,1)
 facade(25.95,30.85,12.02,24,1.59)
 for i in range(64):
  a=tau*i/64;d=rad(a)
  box(d*14.88+Z*24.56,d*.075,rad(a+pi/2)*.075,Z*1.1,1)
 for z in [24.42,25.06]:band(z,14.91,.066,1,inside=14.83)
 # slit of the observing dome is cut in a vertical plane
 da=math.atan2(-.31,-.82)
 U=rad(da);T=rad(da+pi/2);ctr=Z*34
 for side in (-1,1):
  th=np.linspace(.308,pi/2,76); al=np.linspace(0,pi,129)
  n=side*T*np.sin(th[:,None,None])+np.cos(th[:,None,None])*(np.cos(al)[:,None]*U+np.sin(al)[:,None]*Z)
  mesh(ctr+n*11.96,n,grid(len(al),len(th)),2)
  for j,b in enumerate([.308,.34,.41,.53,.7,.9,1.13,1.39]):
   for i in range(36):
    def loc(a):return ctr+side*T*(12.01*sin(b))+(U*cos(a)+Z*sin(a))*(12.01*cos(b))
    beam(loc(i*pi/36),loc((i+1)*pi/36),.27 if not j else .096,1 if j in [0,2,5] else 3)
  for a in np.linspace(0,pi,21):
   for j in range(12):
    def strip(b):return ctr+side*T*12.025*sin(b)+(U*cos(a)+Z*sin(a))*12.025*cos(b)
    beam(strip(.31+j*.1048),strip(.31+(j+1)*.1048),.138,1)
 for i in range(6):
  a=tau*(i+.24)/6; turret(17.8*cos(a),17.8*sin(a),10,2.0,10 if i%2==0 else 12)
 # wind vanes, signal pennons
 for i in range(8):
  a=tau*(i+.288)/8; c=rad(a)*14.76
  beam(c+Z*24,c+Z*31,.081)
  band(30.9,.146,.37,1,c,s=10)
  for q in [0]:
   u,v=np.meshgrid(np.linspace(0,1,29),np.linspace(0,1,9))
   p=c+X*u[:,:,None]*(6.43-.65*(1-abs(v*2-1))*u)[:,:,None]+Z*(30.72-1.2*q-(v*(1.49-.72*u)+.99*u))[:,:,None]
   mesh(p,Y,grid(29,9),9 if not q else 1,6,i,np.stack([u.ravel(),v.ravel(),u.ravel()*0],1))
def objective():
 # local z coincides with optical axis, zero at the centre of the dome
 def ring(h,r,w,t,m=1,g=1,s=160,b=.033,seed=0):band(h,r,t,m,g=g,s=s,bev=b,inside=r-w,seed=seed)
 lathe([(0,1.89),(8,2.16),(9,2.53),(13.97,2.68),(15,3),(15.1,2.65),(16.32,2.64),(16.4,0)],3,g=1,s=152)
 for h,r,w in [(7,2.35,.42),(9,2.82,.39),(10,2.8,.17),(12.68,2.92,.27),(14.,3,.5),(15.4,3.03,.19),(16,3.14,.21)]:
  ring(h,r,.53,w);ring(h+.049,r+.024,.039,.039,7)
 for i in range(24):
  a=tau*i/24;d=rad(a);v=rad(a+pi/2)
  beam(d*2.51+Z*9.34,d*2.75+Z*14.1,.084,1,1)
  if i%3==0:beam(d*2.4+Z*10,d*3.9+Z*14.48,.23,1,1)
 ring(14.34,4.11,.49,.52,3,1);ring(14.39,4.18,.14,.15,1);ring(14.79,4.16,.33,.14)
 ring(14.92,4,.32,.08,10,2);ring(15.01,3.99,.28,.04,1,2)
 ring(15.2,3.65,.12,.25,1,2);ring(15.5,3.64,.05,.073,7,2)
 ring(15.8,3.44,.195,.33,2,3);ring(16.12,3.44,.13,.07,1,3)
 ring(16.2,3.19,.46,.41,1);ring(16.59,3.09,.26,.032,3);ring(16.61,3.06,.05,.05);ring(16.63,2.86,.054,.034,10)
 ring(16.26,2.74,.35,.29,3);ring(16.54,2.7,.12,.07);ring(16.58,2.6,.12,.044,7)
 # Oil-black spacers, fluted adjusters and knurled collars catch moving light.
 ring(15.017,3.725,.145,.122,3,2)
 ring(15.117,3.695,.059,.067,1,2)
 ring(15.526,3.675,.113,.027,3,2)
 ring(15.556,3.685,.049,.021,1,2)
 ring(16.189,3.371,.086,.114,3,3)
 ring(16.297,3.339,.071,.039,1,3)
 ring(16.635,2.776,.077,.062,1)
 ring(16.649,2.705,.033,.027,3)
 for i in range(120):
  a=tau*i/120; d=rad(a);v=rad(a+pi/2)
  box(d*3.87+Z*15.092,v*.076,d*(.51 if i%5==0 else .21),Z*.13,1 if i%5 else 4,2,i)
  box(d*2.96+Z*16.633,v*.035,d*(.14 if i%5==0 else .058),Z*.024,1 if i%5 else 10,1,i)
  if i%5==0:
   box(d*3.4+Z*16.3,d*.51,v*.207,Z*.22,1,3,i)
   band(16.404,.102,.044,3,d*3.52,g=3,s=16,bev=.009)
   band(16.445,.079,.036,1,d*3.52,g=3,s=16,bev=.013)
   band(16.478,.058,.053,10,d*3.52,g=3,s=16,bev=.019)
   for sector in [-1,1]:
    post=d*3.343+v*.146*sector
    band(16.286,.043,.071,1,post,g=3,s=8,bev=.012)
    box(post+Z*16.358,d*.059,v*.011,Z*.005,3,3)
   box(d*4.1+Z*15.34,d*.31,v*.29,Z*.08,1,2,i)
   band(15.04,.073,.59,1,d*4.17,g=2,s=12)
   for z1 in [15.355,15.435,15.515]:
    band(z1,.096,.032,3,d*4.17,g=2,s=12,bev=.01)
   band(15.607,.104,.041,1,d*4.17,g=2,s=12,bev=.014)
   band(15.641,.064,.061,10,d*4.17,g=2,s=12)
  else:
   box(d*3.253+Z*16.318,d*.123,v*.043,Z*.068,1,3,i)
 # convexo-optical glass
 lathe([(16.06+.37*cos(a),2.49*sin(a)) for a in np.linspace(1.58,0,61)],8,g=1,s=184)
 for i in range(16):
  a=tau*i/16
  b=np.linspace(0,1,12);c=np.linspace(0,1,9);u,v=np.meshgrid(b,c)
  ph=a+.51*u+v*.398;rho=1.21+u*1.27
  p=np.stack([rho*np.cos(ph),rho*np.sin(ph),16.463+.067*v-.03*u],2)
  mesh(p,Z,grid(12,9),12,4,i,np.stack([u.ravel(),v.ravel(),u.ravel()*0],1))
t=time.time()
nshadow=0

def terrain():
 global nshadow
 # Graded spacing with highest resolution near the island.
 ax=np.r_[np.arange(0,238,.45),np.geomspace(238.1,2150,246)].astype('f')
 ax=np.r_[-ax[:0:-1],ax]
 x,y=np.meshgrid(ax,ax)
 def n(scale,st=1):
  xx=(x/scale+71.5).astype('f');yy=(y/scale*st+111).astype('f')
  return cv2.remap(rng.normal(size=(512,512)).astype('f'),xx,yy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
 def clip(v):return np.clip(v,0,1)
 def smooth(v):return clip(v)**2*(3-2*clip(v))
 r=np.hypot(x,y)
 l=n(28); a=n(11); b=n(4);c=n(1.55);d=n(.76);e=n(78)
 # crescent slip faces under a crosswind
 f=x*.089-y*.168+l*1.08+a*.126+.54*np.sin(y*.143)
 phase=f*.5+.43*np.sin(f+.38)
 fold=1.045-np.sqrt(.017+np.sin(phase)**2)
 sand=1.67*l+1.26*e+4.04*fold+.31*a+.074*b+.014*c
 h=-1+sand+smooth((r-135)/170)*(7+5*e+2*a)
 rock=np.zeros_like(x)
 def mesa(xc,yc,rx,ry,ht,tip=.38):
  dist=np.hypot((x-xc)/rx,(y-yc)/ry)+.071*l+.038*a+.014*b+.005*c+.002*d
  # isolated eroded towers on a talus skirt
  top=np.clip(1.-dist,0,1)
  cliff=(.18*top**1.32+.218*smooth((top-.07)/.42)+.432*smooth((top-(1-tip)*.74)/.152)+.113*smooth((top-.54)/.064))
  flute=np.sin(18.*dist+1.8*b+.86*a)
  cliff*=.92+.089*l+.035*a+.017*b+.008*c+.018*flute
  return ht*cliff
 for spec in [(-122,65,78,60,45,.43),(-184,20,48,58,53,.46),(-147,-76,53,90,40,.35),(-72,153,47,39,36),(93,88,76,56,39,.38),(131,69,34,33,42,.58),(191,80,47,58,82,.46),(155,-42,59,107,51,.44),(138,-125,53,55,43,.45),(-215,285,106,75,98),(18,262,66,70,39,.39),(274,261,117,106,93),(-18,105,38,57,19)]:
  # restrict the evaluations to the local rectangle
  xc,yc,rx,ry=spec[:4]
  ix=np.searchsorted(ax,[xc-rx*1.42,xc+rx*1.42]);iy=np.searchsorted(ax,[yc-ry*1.42,yc+ry*1.42]); q=np.s_[iy[0]:iy[1],ix[0]:ix[1]]
  arr=(x,y,l,a,b,c,d)
  x,y,l,a,b,c,d=(v[q] for v in arr)
  rock[q]=np.maximum(rock[q],mesa(*spec))
  x,y,l,a,b,c,d=arr
 dist=r+np.clip(r/25,0,1)*(b*1.68+a*2+c*.84+d*.61)
 center=15*smooth((34-dist)/21)+7*smooth((24-dist)/3)+2*smooth((42-dist)/29)
 h=h*(1-smooth((38-r)/18))+rock+center*.61
 ridge=smooth((r-240)/335)*((16+np.abs(n(161))*13+e*7+l*3+1.4*a+.71*b)*(1+.36*np.sin(y*.015)))
 h+=ridge+smooth((r-490)/1100)*(31+19*n(234)+14*e)
 # Roll the far ridges under an uneven horizon. Never slice every buttress on a plane.
 shoulder = 22.+.063*r+13*smooth((x-20)/120)+3.7*e+2.76*l+.85*a
 h -= .67*np.logaddexp(0.,(h-shoulder)*.31)/.31
 h = np.logaddexp(-6.,h)
 rock = clip((rock+center)/6)
 # Repose and small-scale wash at the feet, with an intact stratified cliff crest.
 talus = cv2.GaussianBlur(h,(0,0),2.3)
 apron = np.maximum(talus-h,0)
 h += .65*apron+.31*cv2.GaussianBlur(apron,(0,0),4.3)
 h = cv2.GaussianBlur(h,(0,0),.62).astype('f')
 # Exposed beds recede at unequal rates. No common ceiling, no hard stair steps.
 bed=h*1.73+.33*l+.14*a+.047*b
 h += rock*(.264*np.sin(bed)+.094*np.sin(2.*bed)+.172*b+.09*c+.065*d)
 h += (.051*d+.092*c)*(1-rock)*smooth((r-31.)/15.)
 rock = clip(rock+apron*.29)
 from settlement import district
 road,contact,planted = district(ax,x,y,h,rock,box,beam,lathe,band,turret,mesh,grid)
 from weathering import deposit
 deposit(ax,h,rock,road,planted,contact,mesh)
 # vertex accessibility from multi-radius horizons
 h=h.astype('f');occ=0
 for s in (2,6,16,43):
  occ+=clip((cv2.GaussianBlur(h,(0,0),s*.8)-h)*3./s)
 dy,dx=np.gradient(h,ax,ax)
 normal=np.stack([-dx,-dy,np.ones_like(h)],2);normal/=np.linalg.norm(normal,axis=2,keepdims=True)
 p=np.stack([x,y,h],2)
 extra=np.stack((rock,np.exp(-occ*.69)*contact,road),2)
 mesh(p,normal,grid(len(ax),len(ax)),20,extra=extra.reshape(-1,3))
 nshadow=sum(i.size for i in I)  # Include terrain as a caster.
def build():
 if V: raise ValueError('build once in a fresh process')
 mainTower();objective();terrain()

def save(dest='world.bin'):
 with open(dest,'xb') as f:
  np.array([nv,sum(i.size for i in I),nshadow],dtype=np.uint32).tofile(f)
  for v in V:f.write(v.tobytes())
  for i in I:f.write(i.tobytes())
 print('total',nv,'vertices',round(time.time()-t,2),'seconds')
if __name__=="__main__":build();save()
