import pace
"""A district revealed from the coffee. Buildings translate rigidly, opening on independent hinges."""
from studio import *
import market
from garden import Garden
from arrive import Arrival
from viaduct import Railway,track

# kind, seed, x,y, bay width, yaw, landing height, start, travel, first light
PLOTS=[
('cafe',   91,-.107,-.111,.354,0.,.058,28,29,45),
('house',  16,-.438,-.055,.255,-.196,.068,34,35,57),
('arcade', 35, .224,-.069,.261, .144,.052,38,31,60),
('house',  75, .479,-.039,.212, .163,.058,44,34,68),
('arcade', 23,-.511, .203,.148,-.33,.066,47,35,70),
('house',  40, .49, .213,.153, .24,.081,52,31,77),
('arcade', 50,-.361, .449,.149,-.376,.092,46,32,71),
('house',  21, .341, .471,.152, .42,.095,49,35,75),
('prang',  15, .002, .409,.278, .034,.103,41,41,73),
('prang',  25,-.252, .335,.209,-.072,.104,49,39,75),
('prang',  45, .258, .334,.211, .17,.117,51,40,76),
]
class City:
    def __init__(self,C):
        self.houses=[];self.lamps=[]
        collection('04 | Lalit market and old town')
        for i,(kind,seed,x,y,w,a,height,start,span,wake) in enumerate(PLOTS):
            foot=obj('Foundation | '+kind+' '+str(seed),at=(x,y,height))
            m=market.build(kind,seed)
            m.root.parent=foot
            m.root.scale=(w,w,w)
            foot.rotation_euler.z=a
            m.brightness=1.41+.18*sin(seed*3.5)
            front=.161 if i==0 else (.139 if kind=='prang' else .124)
            box('Wharf | basalt',(0,-w*front*.51,-.222),(w*1.075,w*(1.03+front),.424),C.slate,w*.066,foot)
            box('Wharf | copper',(0,-w*front*.52,-.019),(w*1.073,w*(1.041+front),.018),C.brass,.0048,foot)
            box('Wharf | kerb',(0,-w*front*.54,-.009),(w*1.089,w*(1.067+front),.018),C.slate,.0032,foot)
            line=box('Wharf | floor light',(0,-w*(.525+front),-.016),(.942*w,.0091,.0034),C.ember,.001,foot)
            if kind=='prang':
                light=lamp('Warm | recessed uplight',(w*.131,-w*.693,.113),.53,0xffad4d,.042,par=foot)
                power=2.94 if i==8 else 1.36
            else:
                light=lamp('Warm | wet pavement',(0,-w*.557,.056),.12,0xffb054,.037,par=foot)
                power=.238 if i==0 else .067
            self.houses.append((foot,m,line,light,power))
        collection('05 | The quay')
        self.jetty=obj('Quay | jetty')
        j=self.jetty
        spin('The common | base',[(0,-.177),(.573,-.169),(.749,-.126),(.783,-.039),(.781,-.021),(.779,-.016),(.774,-.009),(.772,0),(0,0)],C.slate,par=j,N=170)
        for z,r,radius,m in [(-.034,.785,.006,C.brass),(-.02,.782,.003,C.copper),(-.009,.774,.002,C.brass)]:
            ring('The common | cornice',r,radius,z,m,j,N=240)
        for i in range(22):
            a=i*tau/22-.112
            p=V((.611*sin(a),-.611*cos(a),0))
            h=.084+.016*cos(3*a)
            rod('Mall | lamp column',p,p+Z*h,.00265,C.obsidian,j,9,.00171)
            rod('Mall | brass foot',p,p+Z*.019,.0042,C.brass,j,9,.00367)
            rod('Mall | crown',p+Z*h,p+Z*(h+.009),.0057,C.brass,j,8,.0087)
            l=bead('Lantern | street',p+Z*(h+.015),(.0069,.0069,.0127),C.ember,j,N=10)
            rod('Lantern | cap',p+Z*(h+.026),p+Z*(h+.033),.0087,C.brass,j,8,.001)
            self.lamps.append((l,62+min(i,22-i)*2+sin(a)))
        # Lamps set flush into the crossing line up with the service bay.
        self.guide=[]
        for i in range(12):
            a=i/11
            x=-.1001+.03894*a
            y=-.444-.284*a
            depth=.0021 if y<-.62 else .00046
            stroke=box('Arcade | pavement inlay',(x,y,depth),(.032,.0088,.00073),C.lume,.00019,j)
            stroke.rotation_euler.z=.136
            self.guide.append(stroke)
        self.road=Railway(C)
        self.garden=Garden(C,j)
        self.arrival=Arrival(C,self.houses[0][0])
    def set(self,f):
        opening=[];rise=[]
        for i,(foot,m,line,light,power) in enumerate(self.houses):
            kind,seed,x,y,w,a,height,start,span,wake=PLOTS[i]
            s=sm(start,start+span,f)
            travel=w*(2.585 if kind=='prang' else 1.56 if kind=='arcade' else 1.061 if kind=='cafe' else 1.448)+.018
            foot.location.z=-travel*(1-s)+height*s
            u=sm(wake,wake+(24 if kind!='prang' else 35),f)
            m.wake(u)
            light.data.energy=power*sm(0,.71,u)
            line.color[3]=.71*sm(.014,.47,u)
            opening.append(round(u,5));rise.append(round(foot.location.z,6))
        self.jetty.location.z=-.562+.609*sm(27,64,f)
        for o,t in self.lamps:o.color[3]=sm(t,t+4,f)
        for i,filament in enumerate(self.guide):
            t=87.41+i*.604
            filament.color[3]=(.16+.758*gauss((f-t)/2.064))*sm(t-2,t,f)*sm(103+i*.242,99+i*.242,f)
        train=self.road.place(f)
        return dict(wake=opening,base_z=rise,quay=self.jetty.location.z,**train,**self.garden.set(pace.road(pace.now)),**self.arrival.set(pace.cup(pace.now),train['rail_angle']))
