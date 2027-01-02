"""A physical, driven astronomical dial. Local XY, face +Z, radius 1."""
from studio import *

class Dial:
    def __init__(self,parent,compact=False):
        self.root=obj('Ephemeris | mount',par=parent)
        root=self.root
        metal=patina(mat('Electrum | hairline',0xffbf63,.215,.89,glow=.195 if compact else .011),
                     121,.00016,.19,roughness=(.16,.32))
        enamel=patina(mat('Oxbow | vitreous enamel',0x0f3c48,.26,.28,glow=.51 if compact else .046,coat=.44),
                      6,.00044,.16,colors=(0x051f2b,0x1f6661))
        black=mat('Rhodium | index',0x142028,.24,.69)
        light=mat('Lunar chart | porcelain',0xffda91,.235,.34,glow=2.7 if compact else .62)
        signal=colorDriven(mat('Signal | verdigris',0x5efbdf,.21,.42,glow=.22),5.7)
        spin('Ephemeris | stepped case',[(0,-.028),(.989,-.026),(1,-.002),(.997,.012),(.968,.017),(.947,.001),(0,0)],metal,par=root,N=160)
        spin('Ephemeris | enamel',[(0,.001),(.955,.001),(.937,.009),(.92,.011),(0,.009)],enamel,par=root,N=160)
        for r,g,a in [(1,.004,black),(.964,.009,metal),(.942,.004,light),(.841,.004,metal),(.825,.006,black),(.811,.003,metal),(.691,.006,metal),(.547,.004,light),(.406,.003,metal),(.229,.011,metal)]:
            ring('Ephemeris | turned border',r,g,.016,a,root,N=150,K=7)
        self.ring=obj('Ephemeris | azimuth',par=root)
        for i in range(96):
            a=i*tau/96
            high=i%4==0
            z=box('Azimuth | graticule',(.889*cos(a),.889*sin(a),.016),(.075 if high else .033,.012 if high else .006,.01),light if high else metal,0,self.ring)
            z.rotation_euler.z=a
        self.dots=[]
        for i in range(24):
            a=i*tau/24
            r=.772
            outer=bead('Ephemeris | signal',(r*cos(a),r*sin(a),.021),(.014,.014,.007),signal,root,N=10)
            self.dots.append(outer)
        self.sat=obj('Ephemeris | eccentric',par=root)
        for i in range(3):
            a=i*tau/3
            rail=ring('Ephemeris | orbit',.336,.005,.023,metal,self.sat,N=100,K=6)
            rail.location=(.302*cos(a),.302*sin(a),.002*i)
            moon=bead('Ephemeris | satellite',(.638*cos(a),.638*sin(a),.033),(.047,.047,.013),light if i==0 else metal,self.sat,N=20)
        self.star=obj('Ephemeris | compass rose',par=root)
        for i in range(8):
            z=mesh('Ephemeris | lancet',[(.083,0,.032),(.213,.06,.032),(.525 if i%2==0 else .356,0,.032),(.213,-.06,.032),(.21,0,.047)],
                   [(0,4,1),(1,4,2),(2,4,3),(3,4,0)],metal if i%2 else light,self.star,False)
            z.rotation_euler.z=i*tau/8
        ring('Ephemeris | boss',.111,.017,.035,metal,root,N=64)
        self.stone=bead('Ephemeris | luminous pole',(0,0,.04),(.099,.099,.017),signal,root,N=32)

    def step(self,phase,charge):
        self.sat.rotation_euler.z=phase
        self.ring.rotation_euler.z=-phase*.21
        self.star.rotation_euler.z=-phase*.58
        self.stone.color[3]=.06+.76*charge
        for i,o in enumerate(self.dots):
            o.color[3]=.021+.75*sm(i-.4,i+1.,charge*25.)+.21*gauss((i-25*charge)/2.)
