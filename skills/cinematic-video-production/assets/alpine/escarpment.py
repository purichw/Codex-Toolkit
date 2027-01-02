"""Rock beds, plants and anchor hardware for the stationary foreground."""
from studio import *
from mathutils.noise import noise as noise3


def cliff(stone, bronze, steel, basalt):
    rng=Random(1181)
    R=rng.uniform
    # A stepped plinth. The undisturbed core intersects the excavated benches.
    for i in range(4):
        box('Footing',(-3.1,0,-.72-.33*i),(5.7-.27*i,4.9-.15*i,.35),basalt,.045)
    box('Uncut core',(-3.8,0,-3.11),(5.68,7.9,3.82),stone,.25)
    for i in range(19):
        rod('Edge stud',(.33,-2.61+i*.29,-.313),(.364,-2.61+i*.29,-.313),.032,bronze,N=6)
    for i in range(5):
        y=-2.12+i*1.06
        rod('Deck corbel',(-.74,y,-1.345),(.19,y,-.45),.090,steel,N=6)
        box('Gusset',(.15,y,-.51),(.186,.30,.135),bronze,.016)
    # Exposed faces share a dip and the same procedural rock coordinate system.
    beds=[stone]
    for i,(dark,light) in enumerate([(0x1d2730,0x847665),(0x20212c,0x716056),
                                     (0x191d23,0x61584c),(0x23242b,0x9a856d)]):
        beds.append(patina(mat('Semischist',dark,.74),6,.012,.5,(1.8,2.,5.3),
                           colors=(dark,light),roughness=(.43,.92)))
    for d,l in [(0x203027,0x838f32),(0x353a24,0xb4a541)]:
        beds.append(patina(mat('Lichen',d,.81),18,.012,.4,colors=(d,l)))
    leaves=[mat('Foliage',v,.52) for v in (0x11291f,0x3a642d,0x84872f,0x6c9334,0xc1a248,0x86442a)]
    leaf_v,leaf_f,leaf_m=[],[],[]
    def blade(a,b,side,kind):
        start=len(leaf_v)
        mid=a.lerp(b,.54)+V((0,0,.014))
        leaf_v.extend([a,mid+side,b,mid-side])
        leaf_f.append((start,start+1,start+2,start+3))
        leaf_m.append(kind)
    def flora(p,amount):
        for _ in range(amount):
            a=R(0,tau)
            dx,dy=cos(a),sin(a)
            length=R(.053,.265)
            spread=R(.19,.95)
            b=p+V((dx*spread,dy*spread,R(.4,1.38)))*length
            blade(p,b,V((-dy,dx,.1))*R(.007,.024),rng.choice((0,1,1,2,3,4)))
        if rng.random()<.42:
            tip=p
            a=R(0,tau)
            for j in range(rng.randint(6,15)):
                b=tip+V((R(.003,.037),R(-.026,.024),R(-.064,-.027)))
                blade(tip,b,V((0,.004,0)),0)
                a+=2.4
                end=b+V((.035+.049*cos(a),.064*sin(a),R(-.03,.04)))
                blade(b,end,V((-sin(a),cos(a),.34))*.027,rng.choice((0,1,1,2,3,5)))
                tip=b
    def boulder(x,y,z,rx,ry,rz):
        N=22
        layers=[(-1,.63),(-.81,.94),(-.37,1.),(.36,.96),(.71,.865),(.88,.67),(1,.33)]
        phase=R(0,tau)
        angles=[j*tau/N+phase+R(-.083,.083) for j in range(N)]
        radial=[R(.79,1.15) for j in range(N)]
        vtx=[]
        for h,width in layers:
            for v,rad in zip(angles,radial):
                k=rad*width*R(.91,1.09)
                u=x+rx*cos(v)*k-.16*h*rz
                w=y+ry*sin(v)*k
                chip=noise3(V((u*3,w*3,z*7)))
                elev=z+h*rz+.074*(w-y)-.14*(u-x)+.045*chip
                vtx.append((u,w,elev))
        faces=list(grid(N,len(layers)))
        faces.extend([tuple(reversed(range(N))),tuple(range(len(vtx)-N,len(vtx)))])
        rock=mesh('Layered rock',vtx,faces,beds,smooth=False,r=.012)
        base=rng.randrange(5)
        for f in rock.data.polygons:
            f.material_index=base if rng.random()>.12 else rng.randrange(5)
            if f.normal.z>.55 and f.center.z>z+.38*rz:
                if rng.random()<.13:f.material_index=rng.choice((5,5,6))
                if rng.random()<.33:flora(f.center.copy()-V((0,0,.020)),rng.randint(8,13))
    for tier in range(13):
        y=-5.1
        while y<3.4:
            half=R(.34,1.03)
            x=R(-1.26,-.67)+.092*tier
            z=-1.38-.303*tier+.056*y+R(-.16,.09)
            if y<-2.6:z-=.43+.32*(-2.6-y)
            boulder(x,y,z,R(.92,1.27),half,R(.158,.365))
            y+=half*R(.9,1.47)
    for i in range(47):
        x,y=R(-3.1,.06),R(-4.55,-2.89)
        boulder(x,y,-2.16-.25*(-2.9-y)+R(-.25,.28),R(.30,.85),R(.34,.72),R(.29,.56))
    # Vines descend from the lip of the deck.
    for pos in range(56):
        y=R(-2.81,2.45)
        x=R(.118,.202)
        if y>.62 and rng.random()<.69:continue
        root=V((x,y,-.55))
        for j in range(rng.randint(1,3)):
            tip=root
            heading=R(-.49,.49)
            for k in range(rng.randint(7,28)):
                b=tip+V((R(.009,.043),.034*heading,R(-.056,-.014)))
                blade(tip,b,V((0,.009,0)),0)
                direction=-1 if k%2 else 1
                end=b+V((R(.024,.072),direction*R(.034,.075),R(-.045,.059)))
                blade(b,end,V((.026,-direction*.016,.025)),rng.choice((0,1,1,2,3,4)))
                tip=b
            if rng.random()<.70:flora(tip,11)
    canopy=mesh('Fringe of sedge and dwarf ivy',leaf_v,leaf_f,leaves,smooth=False)
    canopy.data.polygons.foreach_set('material_index',np.array(leaf_m,dtype='i'))


def anchor(cable,steel,bronze,wood):
    # Terminate both ropes at a supported bracket, with visible collars and studs.
    x=-1.88
    z=cable(x)-.089
    box('Headstock',(x,0,z),(.245,.929,.73),steel,.027)
    box('Tie beam',(-1.956,0,z-.263),(.251,4.17,.25),wood,.016)
    for j in (-1,1):
        box('Cleat',(x+.13,.36*j,z),(.078,.07,.709),bronze,.009)
        for dy in (-.301,.301):
            rod('Cleat nut',(x+.113,dy,z+j*.259),(x+.174,dy,z+j*.259),.04,bronze,N=6)
    for delta in (0,.178):
        for u,v,r,m in [(.071,.32,.084,steel),(.311,.37,.093,bronze),(.37,.53,.053,steel)]:
            rod('Socket',(x+u,0,cable(x+u)-delta),(x+v,0,cable(x+v)-delta),r,m,N=16)
