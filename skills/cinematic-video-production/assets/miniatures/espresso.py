"""Copper, optical porcelain and espresso. A parametric free surface for a single impact."""
from studio import *
from collision import OX,OY,HIT,FLOOR,CONTACT,THIN,ACCEL,axis,boundary

def pottery(C):
    collection('01 | Porcelain and copper')
    spin('Cup | wheel thrown shell',[(0,-.936),(.493,-.936),(.59,-.932),(.635,-.915),(.692,-.875),(.749,-.79),(.798,-.696),(.838,-.59),(.875,-.47),(.914,-.349),(.96,-.189),(1.01,-.074),(1.043,-.018),(1.054,.022),(1.057,.036),(1.054,.05),(1.043,.058),(1.027,.056),(1.014,.041),(1.,.014),(.985,-.034),(.93,-.18),(.70,-.56),(0,-.735)],C.green,N=432,mod=lambda t,z:.009*sm(-.092,-.25,z)*sm(-.87,-.72,z)*cos(88*t))
    spin('Lip | inner porcelain',[(1.05,.049),(1.04,.061),(1.021,.063),(1.006,.058),(.996,.05),(.988,.037),(.985,.01),(.98,-.05),(.956,-.081)],C.cream,N=240)
    for z,R,r,material in [(.054,1.046,.0069,C.brass),(.031,1.056,.003,C.brass),(-.009,1.047,.0026,C.copper),(-.847,.714,.007,C.brass),(-.883,.695,.009,C.chrome)]:
        ring('Cup | fired enamel',R,r,z,material,N=252)
    for k in range(3):
        ty=[(-.093,.921),(-.041,1.116),(-.039,1.224),(-.075,1.337),(-.149,1.426),(-.246,1.433),(-.342,1.389),(-.456,1.248),(-.536,1.094),(-.61,.911),(-.624,.743)]
        pts=[]
        for i in range(len(ty)-1):
            p0,p1,p2,p3=[np.array(ty[min(len(ty)-1,max(i+j,0))]) for j in (-1,0,1,2)]
            for u in np.arange(8)*.125:
                z,r=.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
                pts.append((r*cos(.38),r*sin(.38)-[0,.065,-.065][k],z))
        tube('Handle | swept porcelain',pts,.066 if k==0 else .0037,C.green if k==0 else C.brass,res=6)
    spin('Saucer | broad foot',[(0,-1.027),(.67,-1.027),(1.12,-.978),(1.426,-.938),(1.63,-.85),(1.66,-.813),(1.65,-.79),(1.604,-.783),(1.33,-.849),(.774,-.93),(0,-.934)],C.green,N=210)
    ring('Saucer | gilt edge',1.641,.011,-.796,C.brass,N=252)
    ring('Saucer | copper line',1.58,.006,-.791,C.copper)
    box('Worktop | walnut end grain',(0,.24,-1.253),(24,16,.44),C.wood,.032)

def liquid(a):
    m=mat('Crema | micro-foam and espresso oils',0x502614,.196,.008,coat=.078,ior=1.344)
    t=n(m,'TexCoord')
    point=t.outputs['Object']
    movement=n(m,'Attribute')
    movement.attribute_name='Crema drift'
    coord=movement.outputs['Vector']
    broad=n(m,'TexNoise',Scale=3.01,Detail=4.7,Roughness=.535,Distortion=.38)
    plug(m,coord,broad.inputs[0])
    warp=n(m,'VectorMath');warp.operation='SCALE';warp.inputs['Scale'].default_value=.343
    plug(m,broad.outputs['Color'],warp.inputs[0])
    sumv=n(m,'VectorMath');sumv.operation='ADD'
    plug(m,coord,sumv.inputs[0]);plug(m,warp.outputs[0],sumv.inputs[1])
    fine=n(m,'TexNoise',Scale=8.73,Detail=4.4,Roughness=.546,Distortion=1.09)
    plug(m,sumv.outputs[0],fine.inputs[0])
    def mathnode(op,a,b):
        r=n(m,'Math');r.operation=op
        for i,q in enumerate((a,b)):
            if isinstance(q,(int,float)):r.inputs[i].default_value=q
            else:plug(m,q,r.inputs[i])
        return r.outputs[0]
    length=n(m,'VectorMath');length.operation='LENGTH';plug(m,point,length.inputs[0])
    edge=mathnode('MAXIMUM',0,mathnode('SUBTRACT',length.outputs['Value'],.67))
    v=mathnode('ADD',mathnode('MULTIPLY',broad.outputs['Fac'],.35),mathnode('MULTIPLY',fine.outputs['Fac'],.65))
    v=mathnode('ADD',v,mathnode('MULTIPLY',edge,.68))
    # A thin wet, translucent lip above the opaque body.
    xyz=n(m,'SeparateXYZ');plug(m,point,xyz.inputs[0])
    w=n(m,'MapRange');w.inputs[1].default_value=.035;w.inputs[2].default_value=.179
    plug(m,xyz.outputs['Z'],w.inputs[0])
    rim=w.outputs[0]
    v=mathnode('ADD',v,mathnode('MULTIPLY',rim,.076))
    clear=mathnode('MULTIPLY',rim,.32)
    if CONTACT:
        # The extremely thin, backlit tip is more translucent. The boost
        # is identically zero on low ripples including the wave at the wall.
        tip=n(m,'MapRange');tip.inputs[1].default_value=.072;tip.inputs[2].default_value=.139 if THIN else .179
        plug(m,xyz.outputs['Z'],tip.inputs[0])
        v=mathnode('ADD',v,mathnode('MULTIPLY',tip.outputs[0],.156 if THIN else .083))
        clear=mathnode('ADD',clear,mathnode('MULTIPLY',tip.outputs[0],.344 if THIN else .131))
    plug(m,clear,bs(m).inputs['Transmission Weight'])
    plug(m,mathnode('ADD',.08,mathnode('MULTIPLY',rim,.258)),bs(m).inputs['Coat Weight'])
    grad=n(m,'ValToRGB');r=grad.color_ramp
    r.elements[0].position=.21;r.elements[0].color=lin(0x150805)
    r.elements[1].position=.866;r.elements[1].color=lin(0xffd892)
    for k,c in [(.495,0x2e1005),(.548,0x502006),(.614,0x864119),(.756,0xd49855)]:
        e=r.elements.new(k);e.color=lin(c)
    plug(m,v,grad.inputs['Fac']);plug(m,grad.outputs[0],bs(m).inputs['Base Color'])
    b=n(m,'Bump',Strength=.16,Distance=.0017)
    micro=n(m,'TexNoise',Scale=342,Detail=2.9)
    plug(m,point,micro.inputs[0]);plug(m,micro.outputs[0],b.inputs['Height'])
    plug(m,b.outputs[0],bs(m).inputs['Normal'])
    rr=n(m,'MapRange')
    rr.inputs[1].default_value=.29;rr.inputs[2].default_value=.711
    rr.inputs[3].default_value=.108;rr.inputs[4].default_value=.375
    plug(m,v,rr.inputs[0]);plug(m,mathnode('MULTIPLY',rr.outputs[0],mathnode('SUBTRACT',1,mathnode('MULTIPLY',rim,.612))),bs(m).inputs['Roughness'])
    return m

class Coffee:
    def __init__(self,C):
        collection('02 | Espresso free surface')
        self.oil=liquid(C)
        self.melt=mat('Espresso | refracting amber',0xb4631d,.038,.012,.038,.53,.79,1.344)
        self.froth=mat('Crema | tiny films',0xbd691e,.094,.21,0,.62,0,1.34)
        self.tau=np.arange(288)*tau/288
        q=OX*np.cos(self.tau)+OY*np.sin(self.tau)
        diam=np.sqrt(.99**2-OX*OX-OY*OY+q*q)-q
        # fixed angular indexing lets normals and cavity travel coherently
        self.r=np.linspace(0,1,207)[:,None]**1.27*diam[None,:]
        self.x=OX+self.r*np.cos(self.tau);self.y=OY+self.r*np.sin(self.tau)
        self.coords=np.stack((self.x,self.y,self.x*0),axis=-1).astype('f')
        faces=grid(len(self.tau),len(self.r))
        self.lake=mesh('Espresso | disturbed surface',self.coords.reshape(-1,3).tolist(),[p[::-1] for p in faces],self.oil)
        self.oilFlow=self.lake.data.attributes.new('Crema drift','FLOAT_VECTOR','POINT')
        self.drop=bead('Single drop | core',(OX,OY,.63),.074,self.melt,N=96)
        self.specks=[]
        gen=Random(40081)
        for k in range(56):
            u=gen.random()
            t=gen.randrange(18)*tau/18+.13+gen.uniform(-.072,.072)
            born=HIT+gen.uniform(4.3,9.1)
            # Start the parcel on the curled rim at birth, not in the cavity.
            q=born-HIT
            swell=gauss((q-7.7)/6.68)
            rr=.142+.0068*q
            edge=rr-(.012*sin(7*t-.076*q)+.006*sin(14*t+.33))*swell+gen.uniform(-.008,.009)
            d=edge+(.059+.018*sin(7*t))*gauss((q-8.4)/5.96)*gauss((edge-rr)/.047)
            vx=gen.uniform(.0057,.0161)
            vz=gen.uniform(.017,.036)
            scale=gen.uniform(.0031,.0141)*(1.09-u*.49)
            h=float(boundary(edge,t,born))-.0021
            w=bead('Crown | ejected drop',(.03,.04,-.2),scale,self.melt,N=12 if scale<.012 else 18)
            self.specks.append((w,born,t,d,vx,vz,scale,h))
        for k in range(3):
            w=bead('Jet | capillary bead',(.03,.04,-.2),.01,self.melt,N=22)
            theta=gen.uniform(0,tau);vx=gen.uniform(.002,.0092);vz=gen.uniform(.011,.018)
            born=HIT+17+k*.85
            if CONTACT:
                theta=.383+(.093+(theta-.383)*.276)*k
                radius=(.0217,.0106,.0068)[k]
                dist=.0039+.0022*k
                level=float(boundary(dist,theta,born))-.003
                self.specks.append((w,born,theta,dist,(.002,.0029,.0038)[k],(.0193,.0148,.0108)[k],radius,level))
            else:
                self.specks.append((w,born,theta,.003,vx,vz,.0103*(1-k*.196),float(boundary(.003,.1,born))))
        # Preserve the random stream of the pre-existing foam field.
        for _ in range(6):gen.random()
        # Foam cells partly submerged in the meniscus, mixed diameters in small clusters.
        rows=[]
        for k in range(94):
            a=gen.uniform(0,tau)
            rad=gen.uniform(.841,.978) if k<61 else gen.uniform(.49,.887)
            for i in range(gen.randrange(2,15)):
                theta=a+gen.uniform(-.069,.069);rho=min(.977,rad+gen.uniform(-.049,.049))
                x=rho*cos(theta)-OX;y=rho*sin(theta)-OY
                rows.append([sqrt(x*x+y*y),atan2(y,x),.0017+.012*gen.random()**4])
        self.fr,self.fa,self.sz=np.array(rows).T
        ncol,nrow=7,5
        i=np.arange(ncol)*tau/ncol
        z=np.linspace(-.2,pi*.5,nrow)[:,None]
        self.dome=np.stack((np.cos(i)*np.cos(z),np.sin(i)*np.cos(z),np.sin(z)*np.ones_like(i)),axis=2).reshape(-1,3)
        self.dome*=np.array([1.,1.,.68])
        self.cells=self.dome[None,:,:]*self.sz[:,None,None]
        faces=grid(ncol,nrow)
        self.bubbles=mesh('Crema | trapped air',self.cells.reshape(-1,3).tolist(),[(np.array(face)+j*len(self.dome)).tolist() for j in range(len(rows)) for face in faces],self.froth)
    def set(self,f):
        self.coords[:,:,2]=boundary(self.r,self.tau,f)
        # Peel the lip away from the hollow, with an outward radial component.
        q=f-HIT
        curl=(.059+.018*np.sin(7*self.tau))*gauss((q-8.4)/5.96)*sm(.2,3,q)*np.exp(-np.square((self.r-.142-.0068*q)/.047))
        self.coords[:,:,0]=self.x+np.cos(self.tau)*curl
        self.coords[:,:,1]=self.y+np.sin(self.tau)*curl
        self.lake.data.vertices.foreach_set('co',self.coords.ravel())
        # Transport the crema in a radial footprint, then allow a slow swirl
        # and the returning ripple to catch it. Do not fix a pattern to world Z.
        back=sm(2.,16.,q)*np.exp(-np.square((self.r-.031*q)/.241))
        drift=self.tau-.00078*f+.019*np.sin(8.*self.r-f*.136)*sm(-2.,19.,q)
        r0=self.r-.033*back-.0145*np.sin(self.r*15-f*.147)*sm(2,13,q)*gauss((q-31)/19)
        uvw=np.stack((r0*np.cos(drift)+OX,r0*np.sin(drift)+OY,self.coords[:,:,2]*.316),axis=-1)
        self.oilFlow.data.foreach_set('vector',np.ascontiguousarray(uvw,dtype='f').ravel())
        self.lake.data.update()
        q=f-HIT
        h=.073-.049*q-.00086*q*q
        self.drop.location=(OX+q*.0012,OY+.00027*q,h)
        self.drop.scale=(.075+.0032*sin(.48*q),.075-.0032*sin(.48*q),.082-.0042*cos(.51*q))
        self.drop.hide_render=q>6
        if CONTACT:
            dx,dy,dz,rz=axis(f)
            self.drop.location=(dx,dy,dz)
            if q>=5:self.drop.hide_render=True
        for o,born,theta,initial,vx,vz,r,z in self.specks:
            u=f-born;d=initial+u*vx
            if CONTACT:
                d=initial+u*(vx*.747)
                vz=vz*.511
                y=z+vz*u-.5*ACCEL*u*u
            else:y=z+vz*u-.00233*u*u
            o.hide_render=u<=0 or y<-.021 or (y<.059 and (OX+d*cos(theta))**2+(OY+d*sin(theta))**2>.994**2)
            if not o.hide_render and CONTACT and u>0:
                surface=float(boundary(d,theta,f))
                if y+r<surface and vz<ACCEL*u:o.hide_render=True
                # Intersect the inner wall before a droplet can pass through
                # the lip of the vessel and emerge through the porcelain.
                if math.hypot(OX+d*cos(theta),OY+d*sin(theta))>.977 and y<.063+r:o.hide_render=True
            if o.hide_render:continue
            o.location=(OX+d*cos(theta),OY+d*sin(theta),y)
            speed=vz-(ACCEL if CONTACT else .00466)*u
            side=vx*.747 if CONTACT else vx
            o.rotation_euler=V((side*cos(theta),side*sin(theta),speed)).to_track_quat('Z','Y').to_euler()
            k=1.03+11.51*abs(speed)
            o.scale=V((1/sqrt(k),1/sqrt(k),k))*r*sm(0,1.35,u)
        a=self.fa+.00078*f
        d=self.fr+.021*np.sin(self.fr*15-f*.147)*sm(2,13,q)*gauss((q-31)/19)
        x=d*np.cos(a)+OX;y=d*np.sin(a)+OY
        s=np.maximum(1.,np.hypot(x,y)/.974);x/=s;y/=s
        h=boundary(np.hypot(x-OX,y-OY),np.arctan2(y-OY,x-OX),f)
        p=self.cells+np.stack((x,y,h),axis=-1)[:,None,:]
        self.bubbles.data.vertices.foreach_set('co',p.astype('f').ravel());self.bubbles.data.update()
        return dict(drop_z=h_drop(f),peak=float(self.coords[:,:,2].max()),trough=float(self.coords[:,:,2].min()),flying=sum(not row[0].hide_render for row in self.specks))
def h_drop(f):
    if CONTACT:return axis(f)[2]
    q=f-HIT
    return .073-.049*q-.00086*q*q
