"""An original shot starter. Coordinates in metres, +Z up, time in 30 Hz frames.
Replace the art in build() and the cue functions in step(), keep their interface.
The same pressure pulse drives the pool, hanging ribs and pendulum at different times.
"""
from studio import *

WIND=11.0
SPEED=6.4
PLUMB=-4.95+.341*35.5  # Slot between two independent blades
CONTACT=2.05
R=1.25
def descent(t):
    return .23*sm(1.52,2.27,t)/sm(1.52,2.27,CONTACT)*(1-sm(2.27,3.07,t))

def court():
    collection('01 | Stone and bronze')
    sand=patina(mat('Limestone',0xd3b394,.58),5,.002,.42,(1,1,3.8),
                (0xbea589,0xe4c6a6))
    tile=patina(mat('Ivory stone',0xffe4be,.22,coat=.26),4,.001,.21,(1,2,5),
                (0xb69779,0xfff5df),roughness=(.19,.38))
    edge=mat('Red brass',0xc57541,.28,.82)
    wall=patina(mat('Rose clay',0xad6042,.57),12,.002,.25,colors=(0x80412e,0xd39268))
    for side in (-1,1):
        for i in range(15):
            y=-7.1+1.27*i
            box('Gallery step',(side*3.58,y,.015),(2.74,1.263,.23),tile,.012)
            box('Threshold',(side*2.25,y,.127),(.058,1.263,.024),edge,.004)
            box('Pool return',(side*2.19,y,-.018),(.035,1.263,.183),wall,.009)
            if i>13:continue
            for j in range(4):
                x=side*(4.12+j*.049)
                box('Column | flute',(x,y,3.27),(.055,.36-.042*j,6.28),sand,.014)
            box('Column | foot',(side*4.196,y,.287),(.287,.445,.314),edge,.017)
            box('Cap',(side*4.196,y,.45),(.291,.45,.015),tile,.004)
        box('Clerestory beam',(side*4.12,1.3,6.42),(.44,20,.29),wall,.021)
        box('Inlay',(side*4.12,1.3,6.27),(.41,20,.023),edge,.004)
    # A real hole and deep reveal, viewed from the negative Y side.
    aperture=spin('Oculus',[(19,0),(3.35,0),(3.27,.07),(3.27,.4),(3.18,.52),(3.18,.6),(3.28,.73),(19,.73)],
                  sand,(0,11.34,2.48),N=224)
    aperture.rotation_euler.x=pi/2
    for r,z,w in [(3.205,.599,.024),(3.37,.731,.014),(3.58,.732,.009)]:
        ring('Sun line',r,w,z,edge,aperture)
    return edge

def horizon(scene):
    collection('02 | Open air')
    bg=scene.world.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value=lin(0xb6ccf2)
    bg.inputs['Strength'].default_value=.29
    sun=bpy.data.lights.new('Winter sun','SUN')
    sun.energy=14;sun.color=lin(0xffd596)[:3];sun.angle=.025
    pose(obj('Winter sun',sun),(9,5.1,5.8),(0,0,0))
    lamp('Sky',(-5,0,6),550,0xc5deff,9,(0,3,1),height=14)
    sky=mat('Dust in the distance',0xffe2b8,1,glow=4.15)
    box('Afterglow',(0,39,7),(65,.2,27),sky)
    for i,tint in enumerate((0x9a6351,0xd09673,0xe6b595,0xffdda6)):
        m=mat('Dune',tint,.73,glow=.32+i*.34)
        n=182
        def crest(x):
            return .63+.54*i+.98*sin(x*.32+2*i)+.26*sin(x*.64+3*i)+.145*sin(x*1.2-3*i)
        pts=[(x,14+i*4+j*1.32,crest(x+j*.65)-j*j*.82) for j in (-3,-2,-1,0,1,2,3) for x in np.linspace(-23,23,n)]
        mesh('Windward ridge',pts,grid(n,7,False),m)

class Pool:
    def __init__(self):
        collection('03 | Reflecting pool')
        n,m=115,402
        u=np.linspace(-2.21,2.21,n)[None,:]
        v=np.linspace(-10.,11.64,m)[:,None]
        self.mesh=np.stack([u+0*v,v+0*u,0*u+0*v],axis=2)
        water=mat('Ink stone pool',0x254450,.073,.695,coat=.47,ior=1.333)
        self.sheet=mesh('Running water',self.mesh.reshape(-1,3),grid(n,m,False),water)
    def step(self,t):
        p=self.mesh
        x,y=p[:,:,0],p[:,:,1]
        front=(y+5.)-SPEED*t+.15*x*x
        z=.0023*np.sin(5.9*y+.27*np.sin(x*7)-2.71*t)*np.cos(x*1.7+1.42*t)
        z+=.0013*np.cos(x*14.5+y*9.31+1.4*t)+.001*np.sin(x*22.3-y*4.3+2.32*t)
        z+=.008*np.exp(-(front/1.17)**2)*np.sin(9*front+.32*np.cos(x*4.15))
        r=np.sqrt(x*x+(y-PLUMB)**2)
        z*=np.minimum(1.,r/.37)
        age=max(t-CONTACT,0.)
        z+=.021*sm(0,.2,age)*np.exp(-((r-age*2.72)/.72)**2-.74*age)*np.sin(11.4*(r-2.72*age))
        dip=max(0.,descent(t)-.23)
        radius=sqrt(dip*(2*R-dip))
        z+=.029*sm(0,.05,dip)*np.exp(-((r-radius)/.092)**2)
        p[:,:,2]=z
        self.sheet.data.vertices.foreach_set('co',p.astype('f').ravel())
        self.sheet.data.update()

class Canopy:
    def __init__(self,foil):
        collection('04 | Timber sails')
        timber=patina(mat('Ash veneer',0xe7bb81,.39),5,.0008,.22,(.2,8,9),
                      (0xbc7855,0xffdeb0))
        self.fins=[]
        n=93
        for i in range(45):
            y=-4.95+.341*i
            pts=[]
            for j in range(n):
                x=-3.64+7.28*j/(n-1)
                z=.51*sin(.95*x-.43*y)+.14*cos(1.81*x+.53*y)-.073*x*x
                for v,w in ((-.09,-.118),(.09,-.118),(.09,.118),(-.09,.118)):
                    pts.append((x,v,z+w))
            fin=mesh('Bent ash',pts,grid(4,n),[timber,foil],smooth=False,at=(0,y,4.82),r=.013)
            for poly in fin.data.polygons:
                poly.material_index=1 if poly.index%4==3 and i%7==0 else 0
            ties=[]
            for side in (-1,1):
                x=side*3.49
                pin=V((x,0,.51*sin(.95*x-.43*y)+.14*cos(1.81*x+.53*y)-.073*x*x))
                line=rod('Hanger',(0,0,0),(0,0,1),.006,foil,N=8)
                ties.append((pin,line,V((4.09*side,y,6.35))))
            self.fins.append((fin,y,ties))
    def step(self,t):
        for fin,y,ties in self.fins:
            q=t-(y+5.)/SPEED-.12
            impulse=sm(-.23,.27,q)
            swing=impulse*(.228*exp(-max(q,0)*1.47)*sin(5.95*q)+.12)
            fin.rotation_euler.y=.045*sin(y*.45)+swing
            fin.location.z=4.57+.24*cos(.66*y)+.39*impulse+.048*sin(1.9*t-y*.6)
            for pin,line,fix in ties:
                line.location=fin.location+fin.rotation_euler.to_matrix()@pin
                delta=fix-line.location
                line.scale.z=delta.length
                line.rotation_euler=delta.to_track_quat('Z','Y').to_euler()
        return self.fins[len(self.fins)//2][0].rotation_euler.y

def build(scene,camera,options):
    foil=court()
    horizon(scene)
    pool=Pool()
    blades=Canopy(foil)
    collection('05 | Suspended weight')
    pigment=patina(mat('Vermilion lacquer',0xd93815,.235,.13,coat=.67),63,.00039,.15,colors=(0x9c0e08,0xfa3e12))
    weight=obj('Counterweight',at=(0,PLUMB,5.8))
    bead('Clay sun',(0,0,-4.32),R,pigment,weight,N=116)
    rod('Cable',(0,0,1.02),(0,0,-3.14),.012,foil,weight)
    spin('Ferrule',[(0,-3.10),(.127,-3.09),(.128,-3.07),(.061,-3.045),(.034,-2.985),(.015,-2.942)],foil,par=weight)
    engraving=obj('Meridian',at=(0,0,-4.32),par=weight)
    engraving.rotation_euler=(.17,-.14,.1)
    for lat,width in [(.41,.0045),(.452,.016),(.49,.004)]:
        ring('Engraved arc',sqrt(R*R-lat*lat),width,lat,foil,engraving,N=192)
    lamp('Bounce',(-2.5,4.35,4.38),325,0xffd59a,1.41,(0,PLUMB,1),height=3.91)
    camera.data.lens=34
    camera.data.dof.aperture_fstop=3.5
    scene.view_settings.exposure=-.97
    def step(k):
        scene.frame_set(k)
        f=k/max(1,options['length']-1)
        t=(f*149-WIND)/30.
        pool.step(t)
        bend=blades.step(t)
        q=max(0.,t-2.74)
        weight.rotation_euler.y=.061*sin(1.51*q)*exp(-.4*q)*sm(0,.22,q)
        weight.location.z=5.8-descent(t)
        engraving.rotation_euler.z=.1+.66*sm(1.52,3.91,t)
        travel=sm(-.14,1.08,f)
        aim(camera,(-.24+.29*travel,-8.62+3.27*travel,1.13+.42*travel),(0,7.25,1.91))
        bpy.context.view_layer.update()
        return dict(gust_y=SPEED*t-5,centre_rib=bend,swing=weight.rotation_euler.y,
                    wave_age=max(0.,t-CONTACT),clearance=weight.location.z-4.32*cos(weight.rotation_euler.y)-R)
    return step
