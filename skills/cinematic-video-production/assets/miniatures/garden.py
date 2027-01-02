"""Independent life on the street. Most small details are batched meshes, never cards."""
from studio import *
import json
from pathlib import Path
class Batch:
    def __init__(self,C):
        self.v=[];self.f=[];self.m=[];self.g=[]
    def add(self,p,f,m):
        base=len(self.v);self.v+=list(p)
        if m not in self.m:self.m.append(m)
        self.g+=[self.m.index(m)]*len(f)
        self.f+=[tuple(base+j for j in a) for a in f]
    def stem(self,p,q,ro,rt,m,N=5):
        along=(V(q)-V(p)).normalized()
        w=along.cross(Z if abs(along.z)<.79 else Y).normalized()
        e=along.cross(w)
        self.add([tuple(pos+r*(w*cos(tau*i/N)+e*sin(tau*i/N))) for pos,r in ((V(p),ro),(V(q),rt)) for i in range(N)],grid(N,2),m)
    def finish(self,name,par=None,smooth=True):
        o=mesh(name,self.v,self.f,self.m,par,smooth)
        o.data.polygons.foreach_set('material_index',np.array(self.g,dtype=np.int32))
        return o

def unit(a):
    return V((cos(a),sin(a),0))
def ellipse(pos,dir):
    return V(pos)+unit(dir)
class Garden:
    def __init__(self,C,foot):
        collection('07 | Canopy and traders')
        self.ground=foot;self.bush=[]
        self.bark=patina(mat('Ebony | wet branches',0x442d1c,.55),90,.00068,.24,(2,2,.11),colors=(0x291c14,0x654b30))
        self.greens=[mat('Canopy | leaf '+str(i),c,.38,0,glow=.018,coat=.247) for i,c in enumerate((0x243f23,0x354d21,0x365625,0x6c8228,0x829a38,0x446934,0x174b32,0x557b37))]
        # Widths were checked against actual awning sweep before placing the plane trees.
        lots=[(-.539,-.235,.176),(-.482,-.276,.14),(-.293,-.323,.191),(.115,-.315,.128),
              (.368,-.256,.203),(.557,-.209,.149),(-.386,.246,.235),(-.238,.531,.277),
              (.437,.356,.297),(-.591,.073,.186),(.598,-.037,.175),(.197,.572,.326)]
        for k,(x,y,height) in enumerate(lots):
            o=self.branch(C,k,height)
            o.parent=foot;o.location=(x,y,-.003)
            self.bush.append((o,x,y,.79+k*.45))
        self.pavement(C)
        self.traffic(C)
    def branch(self,C,seed,h):
        rng=Random(7302+seed*993)
        b=Batch(C)
        q=V((h*rng.uniform(-.08,.093),h*rng.uniform(-.08,.093),h*.61))
        elbow=q*.56+X*h*.071
        b.stem((0,0,0),elbow,h*.037,h*.024,self.bark,7)
        b.stem(elbow,q,h*.023,h*.017,self.bark,7)
        for j in range(8):
            a=2.4*j+rng.random()*.51
            v=unit(a);d=rng.uniform(.112,.269)
            mid=q+(v*d*.67+Z*rng.uniform(.047,.11))*h
            crown=q+(v*d+Z*(.37-d+rng.uniform(-.056,.11)))*h
            b.stem(q-Z*rng.uniform(.01,.168)*h,mid,.014*h,.011*h,self.bark)
            b.stem(mid,crown,.01*h,.005*h,self.bark,4)
            for m in range(6):
                a=j*1.47+m*2.402
                twig=crown+(unit(a)*.115+Z*rng.uniform(-.044,.116))*h
                b.stem(crown,twig,.0049*h,.0017*h,self.bark,3)
                for t in range(7):
                    root=crown.lerp(twig,(t+.5)/7.03)
                    angle=a+rng.uniform(.55,1.527)*(-1 if t%2 else 1)
                    v=unit(angle)*rng.uniform(.058,.12)*h
                    side=v.cross(Z)*rng.uniform(.187,.308)
                    w=root+v*.51+Z*rng.uniform(.006,.034)*h
                    tip=root+v+Z*rng.uniform(-.076,.066)*h
                    rib=w+Z*rng.uniform(.001,.019)*h
                    mat=self.greens[int(rng.uniform(0,len(self.greens)))]
                    b.add([root,w+side,rib,w-side,tip],[(0,1,2),(2,1,4),(0,2,3),(3,2,4)],mat)
        return b.finish('Tamarind | breeze '+str(seed),smooth=True)
    def pavement(self,C):
        # Recessed short curb lane with wet pavers. Shops sit on the inner sidewalk.
        j=self.ground
        road=patina(mat('Rain-soaked basalt',0x252827,.264,coat=.24),130,.00041,.32,colors=(0x102022,0x414444),roughness=(.14,.55))
        spin('Promenade | carriageway',[(.761,.0015),(.62,.0015)],road,par=j,N=232)
        ring('Wet kerb | rear',.62,.0028,.003,C.copper,j)
        ring('Wet kerb | front',.765,.0025,.003,C.brass,j)
        b=Batch(C)
        for a in np.arange(118)*tau/118:
            e=unit(a);side=e.cross(Z)
            b.add([e*r+side*t+Z*.00251 for r,t in [(.688,-.007),(.688,.007),(.692,.007),(.692,-.007)]],[(0,1,2,3)],C.cream)
        for a in [-1.72,-.884,-2.55]:
            e=unit(a);side=e.cross(Z)
            for t in np.arange(-.035,.038,.014):
                b.add([e*r+side*(t+s)+Z*.00235 for r,s in [(.629,-.004),(.629,.004),(.755,.004),(.755,-.004)]],[(0,1,2,3)],C.cream)
        b.finish('Wet street | crossing and lane markers',j,False)
        for x in (-.253,.08,.366,-.433):
            y=-sqrt(.375**2-min(.35,abs(x))**2)
            for i in range(2):
                pos=V((x+i*.017,y,.015))
                rod('Planter | rim',pos-Z*.014,pos,.0062,C.copper,j,9,.0088)
                for g in range(3):
                    rod('Planter | leaf',pos,pos+unit(g*2.39)*.009+Z*(.017+.003*g),.0036,self.greens[3+g],j,4,.0001)
    def traffic(self,C):
        self.fleet=[];self.tires=[]
        self.swept=os.getenv('DOLLY','0')=='1' and os.getenv('CABINS','0')=='1'
        self.rims=[]
        if self.swept:import express
        tyre=mat('Tyres | rubber',0x0e1416,.654)
        carmine=mat('Lacquer | carmine',0x952311,.188,.369,coat=.91)
        onyx=mat('Transport | windshield',0x0a252a,.102,.268,coat=.65)
        bright=mat('Transport | headlights',0xffffcb,glow=10)
        rear=mat('Transport | brakes',0xff2710,glow=5.8)
        # Low autonomous city shuttles circulate in the other direction.
        for i,a in enumerate([1.72,2.62,.325,4.45]):
            root=obj('Transit | shuttle '+str(i+1),par=self.ground)
            paint=[C.cream,carmine,C.green,C.copper][i]
            if self.swept:
                self.rims.append(express.make(C,root,paint,tyre,onyx,bright,rear))
            else:
                body=box('Electric | chassis',(0,0,.02),(.119,.053,.028),paint,.0109,root)
                body.modifiers[0].segments=4
                box('Electric | energy pack',(0.,0,.009),(.082,.046,.006),C.obsidian,.002,root)
                box('Electric | glazing',(-.007,0,.041),(.086,.051,.033),onyx,.0132,root)
                box('Electric | roof',(-.011,0,.057),(.066,.046,.0039),paint,.00187,root)
                for s in (-1,1):
                    box('Window frame',(-.006,s*.025,.043),(.0018,.0018,.027),C.brass,.00051,root)
                    box('Valance',(-.003,s*.026,.023),(.112,.0019,.0033),C.chrome,.00053,root)
                    for x in (-.038,.038):
                        o=rod('Electric | hubs',(x,s*.019,.012),(x,s*.027,.012),.0112,tyre,root,N=14)
                        rod('Electric | hubcap',(0,0,.008),(.0,0,.00844),.0069,C.chrome,o,8)
                        self.tires.append((o,i))
                    box('Front | running light',(.058,s*.014,.024),(.004,.0143,.0056),bright,.00184,root)
                    box('Rear | lamps',(-.058,s*.014,.023),(.004,.014,.0051),rear,.0017,root)
            led=lamp('Street | pool of light',(.069,0,.023),.035,0xffca63,.016,par=root)
            self.fleet.append((root,a,.727 if i!=3 else .655, .038 if i!=3 else -.0317,led))
    def set(self,f):
        for o,x,y,phi in self.bush:
            time=f*.03333-.47*x+.214*y
            hit=gauss((f-77-15*x)/7)
            o.rotation_euler.y=.078*sin(3.8*time+.22*phi)+.023*sin(time*8.37+phi)+.19*hit
            o.rotation_euler.x=.049*sin(time*2.81+.51*phi)
            o.rotation_euler.z=.09*sin(time*2.31+.544*phi)
        for i,(o,offset,radius,step,led) in enumerate(self.fleet):
            u=f-51
            a=offset-step*(u+.071*sin(.25*u))-.17*sm(79,94,f)
            o.location=V((radius*sin(a),-radius*cos(a),.0015 if self.swept else .00215))
            if self.swept:
                for bearing,side in self.rims[i]:
                    # Outer wheels travel further than the inner pair. On
                    # the return lane the shuttle's local forward reverses.
                    heading=1 if step>0 else -1
                    r=math.hypot(radius+heading*side*.023,.0365)
                    bearing.rotation_euler.y=(offset-a)*heading*r/.0106
            o.rotation_euler.z=a+(pi if step>0 else 0)
            led.data.energy=.022*sm(50+i*3,58+i*3,f)
        for o,i in self.tires:
            q=self.fleet[i]
            o.rotation_euler.z=(f-51)*abs(q[3])*q[2]/.0112
        return dict(auto_head=tuple(self.fleet[0][0].location),tree_gust=self.bush[3][0].rotation_euler.y)
