"""Dawn mechanism. Editable example of a different film using the same studio.
Local +Z up. Build once, evaluate poses in arbitrary order, without simulating from zero.
"""
from studio import *
from instrument import Dial

# Customize the brief here. The ring drive, petals, central light and lens have
# distinct response times. All time references are in 30 Hz scene frames.
TRIP = 26
OPEN = 58
LIFT = 66
ENAMEL = (0x031e39, 0x218988)
INNER = (0x913714, 0xffbb4b)
LAMP = 0xffb54a

def spring(x):
    if x <= 0:return 0
    return 1-exp(-4.75*x)*(cos(4.65*x)+4.75/4.65*sin(4.65*x))

def petal(name,length,width,bow,coat,edge,pivot,inner):
    # Shell and fine ribs share the same parametrisation and hinge.
    def surf(u,v):
        s=max(.00002,sin(pi*u))
        z=length*u
        x=bow*sin(pi*u*.99)-(.12 if inner else .206)*u*u
        x+=s**.75*(width*(v*v*.338+.014*sin(7*v*pi)))
        y=(.011+width*s**.7*(.72+.44*u))*v
        return (x,y,z)
    a,b=29,33
    pts=[surf(i/(b-1),j*2/(a-1)-1)for i in range(b) for j in range(a)]
    sheet=mesh(name,pts,grid(a,b,False),coat,pivot)
    mod=sheet.modifiers.new('Rolled sheet','SOLIDIFY');mod.thickness=.007;mod.offset=0
    for v,r in [(-1,.006),(1,.006),(0,.0041)]:
        tube('Gilt rim' if v else 'Centre vein',[surf(t,v) for t in np.linspace(0,1,36)],r,edge,pivot,res=1)
    def chased(u,v):
        x,y,z=surf(u,v)
        return (x-.004,y,z)
    for h in (-1,1):
        for j in range(5):
            t=.084+j*.124
            tube('Filament', [chased(t+.226*v**.782,h*v)for v in np.linspace(.011,.971,13)],.0019,edge,pivot,res=1)
    bead('Petal | tip',surf(1,0),.012,edge,pivot,N=10)

class Bloom:
    def __init__(self,c):
        collection('02 | Spring loaded leaves')
        self.shell=obj('Blossom | rotating carrier')
        self.petals=[]
        line=mat('Gilded edges',0xffcb70,.207,.873,glow=.081,coat=.24)
        for layer,(N,pair) in enumerate(((9,ENAMEL),(7,INNER))):
            finish=patina(mat('Fluted cloisonne',pair[1],.264,.55,coat=.54),8,.00019,.235,(1,6,.31),colors=pair,roughness=(.18,.37))
            for i in range(N):
                h=i*tau/N+layer*.51-.083
                socket=obj('Socket',par=self.shell)
                socket.rotation_euler.z=h
                carriage=obj('Leaf | radial hinge',at=(.241-.08*layer,0,.196+.063*layer),par=socket)
                rod('Pivot', (0,-.064,0),(0,.064,0),.027,c.brass,carriage)
                petal('Petal | %d'%i,.92-.205*layer,.203-.052*layer,.258-.095*layer,finish,line,carriage,layer)
                self.petals.append((carriage,i,layer,h))
        collection('03 | Mechanical sunrise')
        self.pole=obj('Ember | rising cup')
        spin('Ember | sliding stem',[(0,-1.41),(.021,-1.41),(.022,-.31),(.041,-.26),(.043,-.236),(.073,-.221),(.067,-.21),(.021,-.18),(.018,0)],c.brass,par=self.pole,N=36)
        self.spark=mat('Porcelain | underlit',LAMP,.19,.12,glow=1,coat=.414)
        self.jewel=bead('Opal',(0,0,0),.182,self.spark,self.pole,N=80)
        ring('Ember | equator',.184,.006,0,line,self.pole,N=96)
        self.gyro=obj('Gimbal',par=self.pole)
        ring('Meridian',.211,.007,0,c.brass,self.gyro,N=96)
        for i in range(12):
            a=i*tau/12
            bead('Meridian | stud',(.211*cos(a),.211*sin(a),0),.011,line,self.gyro,N=10)
        self.backlight=lamp('Ember | scattered light',(0,0,.014),.01,LAMP,.225,par=self.pole)
        self.anthers=[]
        for i in range(15):
            pivot=obj('Anther | latch',par=self.shell)
            pivot.rotation_euler.z=tau*i/15
            leg=obj('Anther | stem',at=(.121,0,.184),par=pivot)
            l=.42+.053*sin(3*i)
            tube('Anther | stamen',[(.047*sin(t*pi/2),0,t*l)for t in np.linspace(0,1,16)],.004,c.brass,leg,res=2)
            bead('Anther | socket',(.047,0,l),(.017,.017,.033),line,leg,N=14)
            bead('Anther | amber',(.047,0,l+.028),.014,c.arc,leg,N=14)
            self.anthers.append(leg)
    def step(self,k):
        open_count=0
        self.shell.rotation_euler.z=.42*sm(11,58,k)+.086*sm(58,144,k)
        for p,i,l,a in self.petals:
            delay=3.1*(1+sin(a-.4))+i*.36+16*l
            t=(k-TRIP-delay)/(OPEN+6*l)
            p.rotation_euler.y=.018+(1.245-.36*l+.038*cos(3*a))*spring(max(0,t))
            open_count+=t>0
        for i,st in enumerate(self.anthers):
            st.rotation_euler.y=.19+.232*spring(max(0,(k-LIFT-3*sin(1.46*i))/56.))
        lift=spring(max(0,(k-LIFT)/78.))
        self.pole.location.z=.615+.633*lift
        self.gyro.rotation_euler=(1.49-.517*lift,.19*sin(k*.032),.208+.93*lift)
        power=.03+.26*sm(15,54,k)+.98*sm(52,106,k)+1.37*gauss((k-86)/9.)
        bs(self.spark).inputs['Emission Strength'].default_value=power*1.86
        self.backlight.data.energy=power*36
        return open_count,lift,power

class Basin:
    def __init__(self,c,delay):
        collection('01 | Ripple chamber')
        self.plunger=None
        if delay:
            # In this variant the first opening leaf releases a floating collar.
            # The lower lip drops through z=0 as the outgoing wave starts.
            self.plunger=obj('Latch | impulse collar')
            spin('Latch | recessed crown',[(.502,0),(.529,0),(.536,.009),(.534,.032),
                (.532,.036),(.509,.039),(.502,.036),(.502,0)],c.brass,par=self.plunger,N=160)
            ring('Latch | enamel seam',.535,.0038,.024,c.lume,self.plunger,N=160)
        spin('Pan | brass housing',[(0,-.36),(2.43,-.33),(2.47,.08),(2.45,.12),(2.38,.12),(2.351,.075),(2.34,-.16),(0,-.16)],c.brass)
        self.turn=obj('Turntable')
        ring('Channel | perimeter',2.37,.008,.127,c.arc)
        spin('Enamel | capstan',[(0,-.31),(.484,-.31),(.497,.061),(.45,.093),(.426,.145),(.27,.156),(0,.156)],c.green)
        for r,z in [(.47,.088),(.433,.142),(.284,.154),(.503,.027)]:ring('Base | lathe',r,.014,z,c.brass)
        self.cues=[]
        for i in range(48):
            th=tau*i/48
            a=box('Clutch | tooth',(.470*cos(th),.470*sin(th),.131),(.062,.028,.038),c.brass,.004,self.turn)
            a.rotation_euler.z=th
            o=bead('Clutch | step',(.393*cos(th),.393*sin(th),.157),(.013,.013,.009),c.lume,self.turn,N=10)
            self.cues.append(o)
        n,m=224,142
        theta=(np.arange(n)*tau/n)[None,:]
        r=np.linspace(.459,2.356,m)[:,None]
        self.r=r
        self.grid=np.stack([r*np.cos(theta),r*np.sin(theta),np.zeros((m,n))],axis=2)
        a=mat('Reflecting pool',0x07505e,.117,.491,coat=.6,trans=.054,ior=1.333)
        self.sea=mesh('Water | propagated waves',self.grid.reshape(-1,3),grid(n,m),a)
    def step(self,k,wave_delay):
        self.turn.rotation_euler.z=1.11*sm(7,45,k)+.09*sm(48,120,k)
        if self.plunger:
            frame=k-(TRIP+wave_delay)
            press=sm(-4,2,frame)*(1-sm(3,12,frame))
            self.plunger.location.z=.031-.042*press
        for i,l in enumerate(self.cues):
            l.color[3]=.01+sm(0,8,k)*(.86*gauss((i-min(k*1.7,50))/4.)+.35*sm(i-2,i+3,k*1.7))
        p=self.grid;x,y=p[:,:,0],p[:,:,1];t=k/30.
        p[:,:,2]=.004*np.sin(9*y+1.13*t+np.sin(6*x+.7*t))+.0017*np.cos(19*x+16*y-2*t)
        for when,amp in [(TRIP+wave_delay,.017),(LIFT,.012)]:
            age=max((k-when)/30.,0.)
            start=.534 if wave_delay and when==TRIP+wave_delay else .45
            r=self.r-start-1.09*age
            p[:,:,2]+=amp*sm(0,.15,age)*np.sin(r*34)*np.exp(-(r/.34)**2-1.12*age)
        self.sea.data.vertices.foreach_set('co',p.astype('f').ravel())
        self.sea.data.update()

def build(scene,camera,options):
    c=Palette()
    basin=Basin(c,options['wave_delay'])
    bloom=Bloom(c)
    collection('04 | Gallery')
    rng=Random(18)
    wall=mat('Night velvet',0x052336,.68)
    box('Studio | shadow wall',(0,5.,1.8),(26,.1,14),wall)
    mount=obj('Gallery | zenith',at=(0,3.65,-3.66))
    mount.rotation_euler.x=pi/2
    mount.scale=(4.38,)*3
    dial=Dial(mount)
    for j in range(31):
        x=(j-15)*.31
        y=4.68-.84*(x/4.65)**2
        z=2.16+sin(1.17*x)*.4+.22*cos(5*x)
        rod('Gallery | groove',(x,y,-.61),(x,y,5.3),.048,c.brass,N=12)
        box('Glass | rib',(x-.126,y,2.76),(.184,.078,5.78),c.green,.036)
        rod('Pendant | line',(x,y-.39,z),(x,y-.39,6.87),.007,c.brass,N=10)
        bead('Pendant | practical',(x,y-.39,z),(.064,.064,.121),c.warm,N=16)
    lamp('Lanterns | backwash',(.01,2.47,1.75),29,0xabdeff,4.69,(0,4.76,2.16),height=1.4)
    for side in (-1,1):
        for j in range(6):
            x=side*(2.484+j*.388)
            y=1.24+.72*sin(1.71*j)
            rod('Gallery | columns',(x,y,-.61),(x,y,4.84),.113,c.obsidian,N=24)
            rod('Gallery | reveal',(x-.067*side,y-.082,-.61),(x-.067*side,y-.082,4.84),.011,c.brass,N=12)
            for z in range(7):
                bead('Gallery | pin light',(x,y-.12,.086+z*.44),.022,c.warm,N=14)
    collection('05 | Light')
    lamp('Gallery | strip',(1.6,-.73,3.22),193,0xffdc9c,2.2,(0,0,.46),height=.37)
    lamp('Skylight | softbox',(-3.3,-.4,1.7),277,0x9ceafa,3.,(0,0,.36),height=1.1)
    lamp('Gallery | kick',(1.3,1.6,1.1),79,0xffb254,1.4,(0,0,.56),height=.25)
    lamp('Gallery | edge',(-.78,1.8,2.6),102,0x6ae4ff,1.,(0,0,.6),height=.23)
    lamp('Gallery | face',(.33,-3.47,2.2),48,0xaddcff,1.62,(0,0,.85),height=1.05)
    motes=[]
    for i in range(76):
        p=(rng.uniform(-2.73,2.71),rng.uniform(-.55,1.88),rng.uniform(.14,2.22))
        o=bead('Pollen | pearl',p,rng.uniform(.002,.006),c.arc,N=8)
        motes.append((o,p,rng.uniform(0,tau)))
    camera.data.lens=49
    camera.data.dof.aperture_fstop=.77
    scene.view_settings.exposure=-1.22
    def step(k):
        scene.frame_set(k)
        dial.step(-.47+.527*sm(0,147,k),.24*sm(2,42,k))
        for p in dial.dots:
            p.color[3]*=.175
        basin.step(k,options['wave_delay'])
        count,lift,power=bloom.step(k)
        for obj0,(x,y,z),ph in motes:
            obj0.location=(x+.078*cos(ph+.022*k),y+.103*sin(ph+.016*k),z+.00098*k+.031*sin(ph+.018*k))
        travel=sm(-19,140,k)
        az=-.376+.59*travel
        d=3.53+1.66*sm(8,84,k)-.233*sm(105,167,k)
        alt=1.06+1.89*sm(10,78,k)-.98*sm(82,165,k)
        aim(camera,(sin(az)*d,-cos(az)*d,alt),(0,0,.623-.157*sm(18,57,k)+.268*sm(62,134,k)))
        camera.data.dof.focus_distance-=.177*(1-sm(2,68,k))
        bpy.context.view_layer.update()
        return dict(opening=count,lift=lift,light=power,first_ripple=max(0,k-TRIP-options['wave_delay'])/30.,
                    collar_z=basin.plunger.location.z if basin.plunger else None)
    return step
