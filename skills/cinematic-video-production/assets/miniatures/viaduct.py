"""Low elevated line with path-length parametrisation, two pivot points per bogie pair."""
from studio import *
AA=.879
BB=.846
def track(a,lane=0,z=0):
    return V(((AA+lane)*sin(a),-(BB+lane)*cos(a),z))
_tt=np.linspace(-pi,pi,4097)
_arc=np.hstack(([0],np.cumsum(np.hypot(AA*np.diff(np.sin(_tt)),BB*np.diff(np.cos(_tt))))))
L=float(_arc[-1])
def distance_at(u):
    return float(np.interp(u,_tt,_arc))
def angle_at(s):
    return float(np.interp(s%L,_arc,_tt))

class Railway:
    def __init__(self,C):
        collection('06 | Railway and signals')
        self.root=obj('Viaduct | foot')
        b=self.root
        self.signals=[];self.lit=[];self.cars=[];self.trucks=[]
        self.running_gear=os.getenv('DOLLY','0')=='1' and os.getenv('CABINS','0')=='1'
        glass=mat('Midnight glazing',0x071421,.093,.446,coat=.5)
        shell=patina(mat('Express | brushed champagne',0xccb590,.217,.722,coat=.27),166,.00004,.13,(.22,.22,11))
        pin=mat('Express | deep racing green',0x0b4841,.22,.36,coat=.67)
        scarlet=mat('Rear | tail light',0xff2604,glow=4)
        headlights=mat('Driverless | LED headlight',0xe2fdff,glow=32)
        lantern=mat('Tail bridge | wall washer',0xffb44c,glow=2)
        panels=[colorDriven(mat('Bay | light '+str(k),c,glow=1),p) for k,(c,p) in enumerate([(0xffc379,3.51),(0xf3e0b4,2.68),(0x92d7cf,1.27)])]
        def rail(l,r,h,a):
            tube('Viaduct | long ribbon',[track(a,l,h) for a in np.linspace(-pi,pi,328,endpoint=False)],r,a,b,True,2)
        for sign in (-1,1):
            rail(.022*sign,.0032,.005,C.chrome)
            rail(.049*sign,.0044,-.006,C.brass)
            rail(.046*sign,.0057,-.026,C.copper)
            rail(.032*sign,.015,-.015,C.obsidian)
        rail(0,.022,-.019,C.obsidian)
        # Block signals switch in order along the approach. All anchored to the same stone supports.
        for j,a in enumerate(np.linspace(-pi,pi,38,endpoint=False)):
            foot=track(a,0,-.171)
            rod('Pier | cast',foot,track(a,0,-.046),.021,C.slate,b,10,.014)
            for sign in (-1,1):
                rod('Y support',track(a,0,-.089),track(a,sign*.043,-.019),.0072,C.copper,b,7,.011)
            z=box('Crosshead | sleeper',track(a,0,-.013),(.024,.104,.027),C.obsidian,.002,b)
            z.rotation_euler.z=a
            half=pi/38
            pts=[track(k,.052,-.012) for k in np.linspace(a-half+.002,a+half-.002,12)]
            strip=tube('Signal | embedded in handrail',pts,.00286,C.ember,b,False,2)
            self.signals.append((strip,a))
            if j%2==0:
                pos=track(a,.048,-.007)
                rod('Stanchion',pos,pos+Z*.019,.0026,C.obsidian,b,7)
                t=bead('Pilot | marker',pos+Z*.019,(.004,.004,.007),C.lume,b,N=8)
                self.signals.append((t,a))
        # Shaped continuous shell and cab glazing. Axles follow the arc, not one moving parent.
        self.wheel_r=.0107
        def cab(k):
            root=obj('Automated electric | car %i'%k,par=b)
            nose=k==0;rear=k==3
            a=.111
            outline=[(-.112,.867),(-.109,.972),(-.098,1),(.082,1),(.105,.946),(.112,.791)]
            if nose or rear:outline=[(-.112,.89),(-.107,.985),(-.077,1),(.042,1),(.076,.973),(.097,.876),(.111,.674),(.116,.417),(.118,.061)]
            def xsection(z):
                t=(z-.052)/.032
                return (.038*pow(max(.01,1-abs(t)**4),.25),z)
            verts=[];faces=[]
            for x,q in outline:
                for u in np.arange(24)*tau/24:
                    dy=.038*math.copysign(abs(cos(u))**.52,cos(u))*q
                    dz=.031*math.copysign(abs(sin(u))**.54,sin(u))*q
                    verts.append((x,dy,.048+dz-.019*(1-q)))
            faces=grid(24,len(outline));faces.append(tuple(range(23,-1,-1)));faces.append(tuple(range(len(verts)-24,len(verts))))
            mesh('Streamliner | skin',verts,faces,shell,root)
            box('Undercarriage',(0,0,.021),(.192,.061,.022),C.obsidian,.007,root)
            box('Roof | inset',(-.016,0,.078),(.126,.052,.005),pin,.0024,root)
            for x in [-.055,-.014,.027]:
                box('Roof | grille',(x,0,.081),(.028,.044,.004),C.obsidian,.0018,root)
            for s in (-1,1):
                box('Window band | continuous',(-.015,s*.036,.051),(.181,.0062,.032),glass,.00271,root)
                box('Valance | stripe',(-.01,s*.036,.034),(.175,.0056,.011),pin,.0019,root)
                box('Skirt | narrow inlay',(-.01,s*.039,.029),(.174,.0018,.002),C.brass,0,root)
                for j in range(7):
                    x=-.089+.024*j
                    pane=box('Cab | lit bay',(x,s*.0391,.051),(.0198,.00169,.02),C.lume if (k,j)==(1,3) else panels[(j*j+k)%3],.00079,root)
                    self.lit.append((pane,k,j))
                    if j in (1,5):box('Door | divider',(x,s*.0401,.045),(.0013,.0011,.033),C.obsidian,0,root)
            for x in (-.069,.069):
                for s in (-1,1):
                    wheel=rod('Axle | rolling',(x,s*.018,.0189),(x,s*.027,.0189),self.wheel_r,C.obsidian,root,N=10)
                    self.trucks.append((wheel,k))
            if nose or rear:
                z=bead('Cab | end glazing',(.080,0,.052),(.025,.036,.021),glass,root,N=18)
                z.rotation_euler.y=.443
                for s in (-1,1):
                    bead('Cab marker',(.107,s*.018,.038),(.0057,.0074,.0048),headlights if nose else scarlet,root,N=8)
                if nose:
                    self.head=lamp('Cab | headlight',(.133,0,.039),.114,0xbeebff,.018,par=root)
            else:
                box('Connection | bellows',(.123,0,.041),(.036,.051,.044),C.obsidian,.004,root)
            self.cars.append(root)
        for k in range(4):cab(k)
    def place(self,f):
        t=sm(45,70,f)
        self.root.location.z=-.262+.364*t
        self.root.hide_render=False
        # Analytic integral of a velocity curve with a braking phase and a departure.
        # From the locked camera, the selected lit bay coincides with the impact at F094.
        def integral(q,span):
            u=sat(q/span)
            return span*(u**3-.5*u**4)+max(q-span,0.)
        def journey(f):
            return integral(f-48,14)-integral(f-77,17)
        s=2.911975176468+.0623*(journey(f)-journey(94))+.0574*integral(f-100,13)
        for i,o in enumerate(self.cars):
            center=s-i*.251
            front=track(angle_at(center+.069));back=track(angle_at(center-.069))
            v=front-back
            o.location=(front+back)*.5
            o.rotation_euler.z=atan2(v.y,v.x)+(pi if i==3 else 0)
        for wheel,i in self.trucks:
            if self.running_gear:
                side=1 if wheel.location.y>0 else -1
                wheel.rotation_euler=(-side*pi/2,(s-i*.251)*(1 if i!=3 else -1)/self.wheel_r,0.)
            else:wheel.rotation_euler.z=-(s-i*.251)/self.wheel_r
        for pane,k,i in self.lit:
            pane.color[3]=.09+.91*sm(53+k*2,64+k*2,f)*(.79+.18*sin(1.23*i+.491*k+.077*f))
            if k==1 and i==3:
                pane.color[3]=.14*sm(53,64,f)+.86*sm(88,94,f)
                    # Keep a small trace of the light in the adjacent panes.
            if k==1 and abs(i-3)==1:pane.color[3]*=1-.64*sm(86,95,f)
        for o,a in self.signals:
            when=53+11.6*(a+1.87)%(tau*11.6)
            delta=(distance_at(a)-s+L/2)%L-L/2
            o.color[3]=sm(when-5,when+2,f)*.214+.752*gauss((delta-.172)/.32)
        self.head.data.energy=.116*sm(58,67,f)
        return dict(rail_angle=angle_at(s-.251),rail_z=self.root.location.z,track_m=s,rail_head=tuple(self.cars[0].location))
