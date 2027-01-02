import numpy as np
from math import *
from model import mesh,grid,save,build,rng,O,X,Y,Z
build()
def bird(idx,mode):
 # swifts, broad wrist with an articulated sickle-shaped outer wing
 body=[]
 for s in [-1,1]:
  u,v=np.meshgrid(np.linspace(.025,1.,20),np.linspace(0,1,6))
  lead=.081+.173*np.sin(2.78*u)-.32*u**3
  chord=(.294+.088*np.sin(6.2*u-1.49))*np.sqrt(1.-u**2.66)
  barb=.039*np.maximum(0,u-.46)*np.sin(98.*u)*(v**4)
  wing=np.stack([s*u,lead-v*chord+barb,.036*np.sin(pi*v)*np.sin(pi*u)+.04*np.sin(u*pi)],2)
  mesh(wing,Z,grid(u.shape[1],u.shape[0]),30,7,idx,(mode,1,0))
  tail=np.array([[.008*s,-.16,.0],[.072*s,-.165,.0],[.193*s,-.51,.042],[.048*s,-.383,.027],[0,-.343,.0]])
  mesh(tail,Z,[0,1,3,1,2,3,0,3,4],30,7,idx,(mode,0,0))
 for y,rx,rz,z in [(-.327,.014,.018,0),(-.186,.064,.049,0),(-.012,.094,.081,.0),(.104,.083,.075,.0),(.182,.06,.059,.011),(.229,.058,.058,.032),(.289,.037,.027,.024),(.358,.001,.001,.019)]:
  body.extend([(rx*cos(a),y,z+rz*sin(a)) for a in np.linspace(0,tau,9)])
 mesh(body,Z,grid(9,8),30,7,idx,(mode,0,0))
for mode,count in [(0,42),(1,23),(2,7)]:
 for j in range(count):bird(j,mode)
def points(n,m):
 r=rng.random((n,3))
 corners=np.array([[-1,-1,0],[-1,1,0],[1,-1,0],[1,1,0]],'f')
 corners=np.tile(corners,(n,1))
 idx=np.array([0,1,2,1,2,3],np.uint32)[None,:]+(np.arange(n,dtype=np.uint32)*4)[:,None]
 mesh(np.repeat(r,4,axis=0),Z,idx,m,8,np.repeat(np.arange(n,dtype=np.float32),4),corners)
points(8400,31)
points(2100,32)
save()
