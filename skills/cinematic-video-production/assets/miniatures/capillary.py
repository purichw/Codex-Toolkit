"""Rolled leading edge of the espresso crown. All distances in set units.
Each ligament is part of the free surface until it necks down. Its leading
bead then follows one ballistic path in the same coordinates as the crown.
"""
from studio import *
from math import hypot
from collision import OX,OY,HIT,ACCEL,boundary
def ridge(theta,t):
    q=t-HIT
    w=gauss((q-7.7)/6.68)*sm(0,3.34,q)
    s=.142+.0068*q
    r=s-(.012*np.sin(7*theta-.076*q)+.006*np.sin(14*theta+.33))*w
    z=boundary(r,theta,t)
    displaced=r+(.059+.018*np.sin(7*theta))*gauss((q-8.4)/5.96)*sm(.2,3,q)*np.exp(-np.square((r-s)/.047))
    return np.stack((OX+displaced*np.cos(theta),OY+displaced*np.sin(theta),z),axis=-1)
def coords(o,pts):
    o.data.vertices.foreach_set('co',np.ascontiguousarray(pts,dtype='f').ravel())
    o.data.update()
def unit(q):
    return q/np.maximum(.0000001,np.linalg.norm(q,axis=-1,keepdims=True))
class Capillary:
    def __init__(self):
        # Blade angles reference the maxima of the asymmetric petal profile.
        # The timing differences prevent the entire edge launching together.
        amber=mat('Crema | transparent rolled edge',0xd7853c,.029,.006,.027,.39,.81,1.344)
        tear=mat('Crema | terminal drops',0xe2914a,.023,.008,.031,.46,.88,1.344)
        self.theta=np.arange(288)*tau/288
        self.rim=mesh('Crema | folded meniscus',[(0,0,0)]*2880,grid(10,289)[:-10]+[tuple(k%2880 for k in q) for q in grid(10,289)[-10:]],amber)
        a=tau*np.arange(10)/10
        self.u=np.cos(a)[None,:,None]
        self.v=np.sin(a)[None,:,None]
        self.beads=[]
        details=[
         # peak, birth after impact, radius, outward speed, upward speed
         (1,7.37,.0153,.0119,.0125),(20,8.54,.0089,.0153,.0138),
         (39,6.88,.0123,.0121,.0149),(64,5.93,.0179,.0103,.0174),
         (82,7.46,.0083,.0077,.0158),(102,6.44,.0129,.0137,.0159),
         (125,8.04,.0148,.0089,.0122),(164,7.61,.0163,.0142,.0134),
         (187,6.31,.0102,.0128,.0155),(197,8.89,.0071,.0116,.0119),
         (227,6.97,.0131,.0084,.0152),(246,8.84,.0139,.0074,.0111),
         (264,6.04,.0082,.0121,.0162)]
        for k,(idx,q,r,speed,vz) in enumerate(details):
            tip=bead('Crema | terminal bead '+str(k),(0,0,-.2),r,tear,N=28)
            strand=mesh('Crema | thinning strand '+str(k),[(0,0,0)]*110,grid(10,11),amber)
            theta=self.theta[idx];along=np.array([cos(theta),sin(theta),0.])
            t=q+HIT
            h=(.036+.022*sin(1.684*k)+r)*(.66+.57*r/.017)
            hook=np.array([-.004*sin(theta),.004*cos(theta),h])+along*(r*.816)
            start=ridge(theta,t)+hook
            vel=along*speed+np.array([.0027*sin(k),.0017*cos(k),vz])
            self.beads.append((idx,tip,strand,r,t,start,vel,hook))
    def set(self,f):
        q=f-HIT;released=0;necked=0
        self.rim.hide_render=q<2 or q>15
        if not self.rim.hide_render:
            p=ridge(self.theta,f)
            prev=np.roll(p,1,axis=0);nxt=np.roll(p,-1,axis=0)
            a=unit(nxt-prev)
            b=unit(np.cross(a,np.stack((np.cos(self.theta),np.sin(self.theta),np.zeros(288)),axis=-1)))
            c=np.cross(a,b)
            amount=sm(1,5,q)*sm(15.21,9.5,q)
            r=(.00411+.00115*np.sin(17*self.theta-.73*q)+.00094*np.sin(39*self.theta+q*.61))
            r+=.0032*np.maximum(0,(p[:,2]-.15)/.11)
            pts=p[:,None,:]+(b[:,None,:]*self.u+c[:,None,:]*self.v)*(r[:,None,None]*amount)
            coords(self.rim,pts)
        for idx,o,ligament,r,t,start,vel,hook in self.beads:
            o.hide_render=ligament.hide_render=True
            dt=f-t
            if dt< -3.53 or dt>34.5:continue
            eta=sm(-3.51,-.31,dt)
            if dt<=.92:
                root=p[idx].copy()
                root[2]-=.003
            if dt<0:
                top=root+eta*hook
            else:
                top=start+dt*vel
                top[2]-=.5*ACCEL*dt*dt
                if top[2]<-.035:continue
                if dt>12:
                    x,y=top[:2]-np.array([OX,OY])
                    h=boundary(hypot(x,y),atan2(y,x),f)
                    if top[2]+r<h or (hypot(*top[:2])>.967 and top[2]<.091+r):continue
                released+=1
            o.hide_render=False
            o.location=tuple(top)
            aspect=1.08+.19*cos(dt*1.17)*exp(-dt*.1) if dt>=0 else 1.13+.14*eta
            o.scale=V((1/sqrt(aspect),1/sqrt(aspect),aspect))*r*max(.001,eta)
            if eta<.04 or dt>.92:continue
            v=unit(top-root)
            a=unit(np.cross(v,[0,1,0]))
            b=np.cross(v,a)
            u=np.linspace(0,1,11)[:,None,None]
            centre=root[None,None,:]+(top-root)[None,None,:]*u
            centre+=u*(1-u)*np.array([hook[0]*-.67,hook[1]*-.67,.013])*eta
            thick=.809-1.781*u*(1-u)
            thick+=.53*(1-u)**3
            neck=sm(-1.92,.54,dt)
            thick*=1-.954*neck*np.exp(-np.square((u-.53)*4.36))
            thick*=max(.0001,eta)*r*sm(.92,.07,dt)
            points=centre+thick*(a[None,None,:]*self.u+b[None,None,:]*self.v)
            ligament.hide_render=False;necked+=1;coords(ligament,points)
        return dict(caps=released,necks=necked)
