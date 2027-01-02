"""The Arrival. Rebuild four design studies for the measured counter and track.
The shutters have individual pivot axes. The valve closes before the last parcel
lands. A single cup and its cradle move on a wet brass guide. No keyframe swaps.
"""
from studio import *
from pathlib import Path
import json
fins,doser,receiver,inlay=json.loads(Path(__file__).with_name('arrival.json').read_text())['assets']
HOT=os.getenv('HOT','0')=='1'
FILL=.05075 if HOT else .044
def flow(u):
    u=sat(u)
    return u*u*u*(10+u*(-15+6*u))
def gate(a,b,f):return flow((f-a)/(b-a))
class Arrival:
    def __init__(self,C,anchor):
        collection('08 | Just in time')
        self.anchor=anchor
        bronze=patina(mat('Escapement | brushed bronze',0xd39d4d,.247,.816),168,.000037,.14,(2,2,.054))
        lacquer=mat('Escapement | petrol green',0x063935,.155,.237,coat=.76)
        enamel=mat('Cream enamel | one cup',0xfff3cf,.186,.053,glow=.09,coat=.493)
        light=colorDriven(mat('Translucent porcelain | backlight',0xffc77a,glow=.2),1.36)
        port=obj('Window | bronze brise soleil',at=(0,-.1365,.2555),par=anchor)
        self.blinds=[]
        self.lamp=box('Transom | light behind the fins',(0,.012,0),(.247,.003,.049),light,.001,port)
        detail=fins['fins']
        for i in range(detail['count']):
            x=(i-6)*detail['pitch_x']
            spindle=obj('Bronze louvre | pivot %02d'%i,at=(x,0,0),par=port)
            box('Shutter | lamella',(0,0,0),(.01851,.0023,.052),bronze,.0006,spindle)
            box('Shutter | jade',(0,-.00126,0),(.01455,.00089,.049),lacquer,.00037,spindle)
            self.blinds.append(spindle)
        for i in (-1,1):
            box('Shutter | cornice',(0,.002,.027*i),(.255,.027,.0038),bronze,.00094,port)
        # Real kiosk integrated with the central counter, forward of the moving awning.
        root=obj('Kiosk | base',at=(.107,-.277,-.011),par=anchor)
        self.root=root
        x=-.215
        self.end=-.115612
        self.start=x
        box('Service | oak fascia',(-.166,.033,.034),(.189,.119,.068),C.wood,.005,root)
        # Physical status light behind shallow fluted bronze. Its opening
        # follows the tray, then settles directly above the matching bay.
        self.spindles=[]
        lit=colorDriven(mat('Dawn | porcelain through brass',0x27575a,.236,.14,glow=.186,coat=.39),2.36)
        for j in range(18):
            cx=-.252+j*.0101
            pivot=obj('Service | tumbler',at=(cx,-.0328,.035),par=root)
            box('Service | tambour',(0,0,0),(.00812,.0027,.066),bronze if j%6==0 else lacquer,.00088,pivot)
            strip=box('Service | prismatic channel',(cx,-.02742,.036),(.00994,.00083,.049),lit,.00039,root)
            self.spindles.append((pivot,strip))
        self.wash=lamp('Arrival | porcelain lamp',(self.end,-.041,.029),.0,0x6dfefa,.037,(self.end,-.211,.011),root,.015)
        box('Service | top',(-.166,.029,.071),(.196,.127,.008),bronze,.003,root)
        box('Rail | undercarriage',(-.166,0,.078),(.19,.06,.006),C.obsidian,.0017,root)
        for i in [-1,1]:
            rod('Rail | glide',(-.251,.019*i,.07936),(-.077,.019*i,.07936),.00214,C.chrome,root,12)
            box('Service | pillar',(x+i*.023,.04,.142),(.009,.012,.131),bronze,.0021,root)
        box('Service | bridge',(x,.018,.219),(.068,.068,.021),lacquer,.005,root)
        rod('Valve | core',(x,0,.204),(x,0,.211),.016,C.chrome,root,24)
        self.valve=spin('Valve | seals',[(.004,0),(.0075 if HOT else .006,0),(.008,.01),(.013,.013),(.012,.016),(.003,.017)],bronze,(x,0,.191),root,26)
        self.dash=box('Coffee | ready indicator',(x,-.016,.220),(.046,.0016,.0042),C.lume,.00058,root)
        self.sled=obj('Rail | carriage',at=(x,0,.0815),par=root)
        spin('Rail | lipped bronze tray',[(0,0)]+receiver['sled_profile']+[(0,.0065)],bronze,par=self.sled,N=48)
        cup=obj('The second cup | lip',at=(0,0,.0065),par=self.sled)
        spin('Coffee | hand thrown porcelain',[(0,0)]+receiver['profile']+[(0,.006)],enamel,par=cup,N=48)
        ring('Coffee | gilt rim',.024,.00138,.0606,bronze,cup,N=48,K=8)
        ring('Coffee | enamel detail',.02502,.00173,.038,lacquer,cup,N=40,K=8)
        pts=[(.024+.014*cos(t),.00175,.034+.0168*sin(t)) for t in np.linspace(-1.645,1.59,16)]
        tube('Coffee | open handle',pts,.00271,enamel,cup)
        espresso=mat('Fresh pour | single origin',0x81370d,.13,.047,glow=.166,coat=.87)
        crema=mat('Fresh pour | cappuccino',0xbc6a23,.263,.016,coat=.28)
        self.level=spin('Coffee | delivered volume',[(0,0),(.0216,0),(.02188,.997),(.014,1),(0,1)],espresso,(0,0,.006),cup,N=40)
        self.film=spin('Crema | relief',[(.0219,-.0024),(.0217,.0011),(.0191,.0013),(.0107,0),(.0021,-.0014)],crema,par=cup,N=40)
        if HOT:
            # Espresso catches a broken ring of crema rather than the bright
            # porcelain floor. Its relief rides the sloshing free surface.
            crema.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin(0x7c3510)
            oil=mat('Fresh pour | microfoam',0xd6944f,.22,.01,glow=.066,coat=.35)
            ribbon=ring('Crema | meniscus',.0184,.00074,.00115,oil,self.film,N=72,K=7)
            rng=Random(7374)
            for i in range(12):
                a=rng.uniform(0,tau)
                rad=rng.uniform(.012,.017)
                b=bead('Crema | bubble',(rad*sin(a),rad*cos(a),.0010),
                       rng.uniform(.00039,.00196),oil,self.film,N=12)
                b.scale.z*=.43
            self.bulk=np.array([tuple(v.co) for v in self.level.data.vertices],dtype='f')
        amber=mat('First light | crema ribbon',0xab5017,.113,.016,glow=.32,coat=.712,trans=.109,ior=1.34)
        self.tag=ring('Cup | service light',.0252,.00146,.0091,C.lume,cup,N=48,K=8)
        self.jet=spin('Valve | falling column',[(.006,i/17.) for i in range(18)],amber,(x,0,0),root,N=24)
        self.jetTheta=np.arange(24,dtype='f')[None,:]*tau/24
        self.jetU=np.linspace(0,1,18,dtype='f')[:,None]
        self.nozzle=lamp('Valve | downlight',(x,-.012,.193),.009,0xffcb7c,.012,(x,0,.126),root,.016)
        self.warm=lamp('Glass | catch',(-.149,-.086,.21),.145,0xffd087,.066,par=root)
        self.reflect=lamp('Glass | night',(-.042,-.131,.192),.051,0x82fff0,.039,par=root)
        # The only travelling light is a local specular off the moving train.
        self.inlay=[]
        for j in range(-12,13):
            a=-.063+j*inlay['angle_step']
            for y,dim,material in ((1.026,(.024,.0072,.0018),bronze),(1.026,(.0155,.004,.00038),C.ember)):
                z=.06312 if material is bronze else .06417
                o=box('Gilt | relief',(sin(a)*y,-cos(a)*y,z),dim,material,.00019)
                o.rotation_euler.z=a
                if material is C.ember:self.inlay.append((o,a))
    def set(self,f,rail):
        u=gate(49,69,f)
        self.lamp.color[3]=u
        for i,b in enumerate(self.blinds):
            trig=fins['fins']
            p=47+abs(i-6)*trig['delay_per_fin']
            b.rotation_euler.z=(1 if i>=6 else -1)*trig['max_angle_rad']*gate(p,p+trig['duration'],f)
        self.valve.location.z=.193-.004*(gate(54,58,f)-(gate(74,77,f) if HOT else gate(73,76,f)))
        t=f-58.
        # Discharge times and inverse ballistic travel, in the units of this set.
        param=doser['jet'];v=param['initial_speed'];g=param['gravity']
        z=.189
        def travel(dt):
            s=max(dt/30.,0)
            return v*s+.5*g*s*s
        tmax=param['duration_frames']+2
        def duration(d):return 30*(sqrt(v*v+2*g*max(d,0))-v)/g
        amount=0
        for j in range(4):
            height=z-.094-amount*FILL
            lag=duration(height)
            amount=sat((t-lag)/tmax)
        wet=.094+amount*FILL
        self.level.scale.z=max(.00001,FILL*amount)
        self.film.location.z=wet-.088+.00031*sin(f*.86)*amount
        self.film.hide_render=amount<.02
        self.level.hide_render=amount<=0
        self.film.scale.x=self.film.scale.y=.1+.9*gate(.014,.42,amount)
        bottom=max(wet,z-travel(t))
        top=z-travel(t-tmax)
        self.top=top
        self.jet.hide_render=bottom>=top
        self.jet.location.z=bottom
        self.jet.scale.z=max(.00001,top-bottom)
        if not self.jet.hide_render:
            # The horizontal area drops with acceleration at constant volume flux.
            level=self.jetU*(top-bottom)+bottom
            speed=np.sqrt(v*v+2*g*np.maximum(0.,z-level))
            parcel=t-30*(speed-v)/g
            radius=.02188*np.sqrt(FILL*30./(tmax*speed))*(1+.024*np.sin(1.71*parcel))
            xyz=np.stack([radius*np.cos(self.jetTheta)+.00017*np.sin(parcel*.701),
                          radius*np.sin(self.jetTheta),self.jetU+.0*self.jetTheta],axis=2)
            self.jet.data.vertices.foreach_set('co',np.ascontiguousarray(xyz,dtype='f').ravel())
            self.jet.data.update()
        # Wait until the last drop is clear of the spout.
        a=gate(77,94,f)
        self.sled.location.x=self.start+(self.end-self.start)*a
        tilt=.08*gauss((f-82)/2.64)-.10*gauss((f-90)/2.6)+.052*gauss((f-96)/1.61)
        self.film.rotation_euler.y=tilt
        if HOT and amount>0:
            coords=self.bulk.copy()
            coords[:,2]*=1.-coords[:,0]*(math.tan(tilt)/max(FILL*amount,.00001))
            self.level.data.vertices.foreach_set('co',coords.ravel())
            self.level.data.update()
        self.nozzle.data.energy=.009*gate(52,61,f)*(1-gate(73,80,f))
        self.warm.data.energy=.141*sm(50,70,f)
        self.reflect.data.energy=.086*sm(80,96,f)
        self.dash.color[3]=.95*gate(73,78,f)
        for j,(pivot,slit) in enumerate(self.spindles):
            focus=gauss((j-13.5)/2.17)
            g=gate(83.+.47*j,88.+.47*j,f)
            after=gate(89.+.56*j,94.+.56*j,f)
            wake=g*(1.-after*(1.-.843*focus))*(1.-.947*gate(100.,112.,f))
            pivot.rotation_euler.z=1.381*wake
            slit.color[3]=.032+.968*wake
        self.wash.data.energy=.062*gate(87,95,f)*(1-.917*gate(100,111,f))
        self.tag.color[3]=gate(76,86,f)*(.504+.468*gauss((f-93)/3))
        for obj,azimuth in self.inlay:
            obj.color[3]=(.19+.26*gate(86,94,f))*gauss((azimuth-rail)/.069)*gate(65,74,f)
        return dict(pour=amount,slide=a,coffee_surface=wet,jet_mm=1000*max(0,top-bottom),receiverX=self.sled.location.x,ready=float(self.dash.color[3]),fins_rad=self.blinds[6].rotation_euler.z)
