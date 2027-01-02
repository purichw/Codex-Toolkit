"""Rock fall below the scarps and fine wind-bent cover in sheltered seams."""
import numpy as np
import cv2


def deposit(ax, h, rock, path, reserved, access, mesh):
    rng = np.random.default_rng(3041)
    x,y = np.meshgrid(ax,ax)
    near = np.hypot(x,y)
    # Restrict scatter to small areas with a cause. Keep traffic and courts clear.
    safe = (near<237.) & (near>18.8) & (path<.064)
    safe &= cv2.dilate(reserved,np.ones((6,6),np.float32))<.5
    dy,dx = np.gradient(h,ax,ax)
    slope = np.hypot(dx,dy)
    diff = cv2.GaussianBlur(h,(0,0),6.5)-h
    eroded = np.clip(cv2.GaussianBlur(rock,(0,0),7.)+.34*diff,0,1)
    scatter = cv2.resize(rng.random((194,194)).astype('f'),h.shape[::-1],
                         interpolation=cv2.INTER_CUBIC)
    patch = cv2.resize(rng.random((87,87)).astype('f'),h.shape[::-1],
                       interpolation=cv2.INTER_CUBIC)
    rank = rng.random(h.shape).astype('f')
    # Hard flints at the foot, no continuous confetti on the dune faces.
    priority = np.clip((.37*patch+.63*scatter-.41)*2.32,0,1)
    density = safe*priority*(slope<1.34)*(.006+.164*eroded)
    i,j = np.where(rank<density)
    count = len(i)
    size = (.087+rng.random(count)**3.1*(.32+1.08*eroded[i,j]))*np.where(near[i,j]<38,1.27,1.)
    stretch = rng.uniform(.35,.99,count)
    tall = rng.uniform(.24,.91,count)
    yaw = rng.uniform(0.,2.*np.pi,count)
    # Two chipped hexagons and an off-centre cap, embedded at their exact vertices.
    ring = np.arange(6)*np.pi/3.
    angle = ring[None,:] + rng.uniform(-.16,.16,(count,6))
    radius = size[:,None]*rng.uniform(.66,1.19,(count,6))
    u = np.cos(angle)*radius
    v = np.sin(angle)*radius*stretch[:,None]
    height = (size*tall)[:,None]
    c,s = np.cos(yaw)[:,None],np.sin(yaw)[:,None]
    dirs = np.stack([c*u-s*v,s*u+c*v],axis=2)
    bottom = np.concatenate((dirs,(-.93*size)[:,None,None]*np.ones((1,6,1))),axis=2)
    top = np.concatenate((dirs*rng.uniform(.43,.99,(count,6,1)),(height*rng.uniform(.41,1.03,(count,6)))[:,:,None]),axis=2)
    mid = np.stack([.136*size,.055*size,height[:,0]],axis=1)[:,None,:]
    points = np.concatenate((bottom,top,mid),axis=1)
    points += np.stack([x[i,j],y[i,j],h[i,j]],axis=1)[:,None,:]
    ids=[]
    for a in range(6):
        b=(a+1)%6
        ids.extend([(a,b,b+6),(a,b+6,a+6),(a+6,b+6,12)])
    tri = points[:,ids,:].reshape(-1,3,3)
    normals = np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    normals /= np.maximum(1.e-6,np.linalg.norm(normals,axis=1))[:,None]
    mesh(tri,np.repeat(normals,3,axis=0),np.arange(tri.shape[0]*3),18,
         seed=np.repeat(rng.random(count),54))
    shade = np.zeros_like(h)
    shade[i,j]=np.clip(.44+size*1.06,.52,1.)
    access *= 1.-np.clip(cv2.GaussianBlur(shade,(0,0),.81)*3.18,0,.73)
    # Bronze tussocks where fine silt and path moisture collect.
    fringe = (diff>-.03)&(slope<.47)&(rock<.19)
    margin = cv2.GaussianBlur(path,(0,0),3.9)
    weight = (.026+.41*margin)*priority*(patch>.53)*fringe*safe
    i,j=np.where((1.-rank)<weight)
    tufts=len(i)
    radii=rng.uniform(.19,.69,(tufts,1))
    t=rng.uniform(0.,np.pi*2.,(tufts,7))
    height=radii*rng.uniform(.51,1.42,t.shape)
    a=np.stack((np.cos(t),np.sin(t),0*t),axis=-1)
    foot=np.stack([x[i,j],y[i,j],h[i,j]-.12],axis=-1)[:,None,:]
    side=np.stack((np.sin(t),-np.cos(t),0*t),axis=-1)*.058
    edge=a*.093+foot
    tip=edge+height[:,:,None]*(a*.54+np.array([.41,.06,1.]))
    blades=np.stack((edge-side,edge+side,tip),axis=2)
    aux=np.tile([[0,0,0],[0,0,0],[.74,1,0]],(tufts*7,1))
    mesh(blades,[0,0,1],np.arange(tufts*21),19,5,np.repeat(rng.random(tufts)*120.,21),aux)
    access[i,j]*=.79
    print('deposits',count,'stones',tufts,'tufts')
