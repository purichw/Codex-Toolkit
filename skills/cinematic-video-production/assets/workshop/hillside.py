"""Distance through an open door. Real terrain and leaves, separate wind clock."""
from studio import *


def hillside(g, wood, moss, deck):
    rng=Random(43419)
    pr=np.random.default_rng(1731)
    slate=patina(mat('Broken pavers',0x6a5641,.41),23,.003,.32,
                 colors=(0x3e3027,0xa77956),roughness=(.23,.59))
    # Broken path meets the shallow pool then continues between trees.
    for i in range(11):
        y=1.20+i*.36
        x=.42+.18*sin(y*2.34)+.196*y
        if 1.34<y<2.24:continue
        z=g.at(x,y)
        t=rng.uniform(.21,.30)
        slab=box('Worn path stone',(x,y,z-.079),(rng.uniform(.39,.61),t,.186),slate,.039)
        slab.rotation_euler=(math.atan((g.at(x,y+.14)-g.at(x,y-.14))/.28),.017,.29*sin(i))
    box('Wet step',(.666,1.156,deck-.113),(1.16,.19,.146),slate,.012)
    for x in (.132,1.13):
        box('Support',(x,1.14,deck-.27),(.126,.187,.39),wood,.009)
    def screen(x,y):
        d=((x-.57)/.69)**2+((y-1.79)/.48)**2+.115*cos(x*11+y*14)
        return abs(x-.42-.18*sin(y*2.34)-.196*y)>.29 and d>.91
    seeds=[]
    for i in range(350):
        x=rng.uniform(-.43,2.32);y=rng.uniform(1.17,4.86)
        if not screen(x,y):continue
        z=g.at(x,y)
        seeds.append((x,y,z))
        if i%3==0:
            radius=rng.uniform(.008,.081)
            ob=bead('Chip',(x,y,z-.01),(radius,radius*.69,radius*.51),slate,N=7)
            ob.rotation_euler.z=rng.random()*tau
    # Narrow blades with pointed ends, clustered in damp ground.
    def fan_batch(plants,loops,colour):
        pts=[];faces=[]
        for x,y,z in plants:
            spread=rng.uniform(.12,.27)
            for k in range(loops):
                h=spread*rng.uniform(.38,1.05)
                a=rng.random()*tau
                tip=rng.uniform(.33,1.3)
                w=rng.uniform(.004,.013)
                anchor=V((x+rng.uniform(-.07,.07),y+rng.uniform(-.07,.07),z-.031))
                b=V((-sin(a),cos(a),0))
                for u in (0.,.42,.72,1.):
                    j=len(pts)
                    v=anchor+V((cos(a)*h*tip*u*u,sin(a)*h*tip*u*u,h*u*(1.-u*.21)))
                    pts.extend([v-w*(1-u*u)*b,v+w*(1-u*u)*b])
                    if u>0:faces.append((j-2,j-1,j+1,j))
        mesh('Damp grass',pts,faces,colour)
    fan_batch(seeds,12,moss)
    foliage=[patina(mat('Tea leaf',t,.45,glow=.018),6,.00039,.25,
             colors=(t,light)) for t,light in [(0x10291d,0x407745),(0x334228,0x86ac34),(0x374b25,0xd5bd4e)]]
    def crown(name,at,radii,count,colors):
        # Five-sided curved leaves, individual tips and rims catch low side light.
        points=[];faces=[];slot=[]
        for i in range(count):
            v=V((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized()
            base=V((v.x*radii[0],v.y*radii[1],v.z*radii[2]))*rng.uniform(.56,1.08)
            a=rng.random()*tau;h=rng.uniform(.42,1.34)*radii[0]*.134
            lead=V((cos(a),sin(a),rng.uniform(-.59,.55)))*h
            wing=V((-sin(a),cos(a),rng.uniform(-.84,.84)))*h*.261
            start=len(points)
            points.extend([base,base+lead*.28-wing*.76,base+lead*.67-wing,
                 base+lead+Z*(h*.22),base+lead*.67+wing,base+lead*.24+wing*.78,base+lead*.51+Z*(h*.14)])
            idx=rng.choices([0,1,2],weights=[.5,.41,.09] if v.z<.34 else [.2,.58,.22])[0]
            for j in range(6):
                faces.append((start+j,start+(j+1)%6,start+6));slot.append(idx)
        o=mesh(name,points,faces,colors,None,True,at)
        o.data.polygons.foreach_set('material_index',np.asarray(slot,dtype=np.int32))
        return o
    flutter=[]
    trunks=mat('Rain-dark bark',0x291b17,.54)
    for a,b,h,r in [(-.21,1.88,2.29,.81),(2.16,2.66,2.58,.91),(-.114,3.34,1.19,.39),
                    (2.43,4.21,1.12,.49),(.167,5.1,1.42,.58),(2.84,5.9,1.64,1.26)]:
        p=V((a,b,g.at(a,b)-.176))
        top=p+V((.117,.193,h))
        rod('Old tea tree',p,top,.051*h,trunks,N=10,tip=.029)
        for i in range(7):
            ang=rng.random()*tau
            v=top+V((r*cos(ang)*.74,r*sin(ang)*.73,rng.uniform(-.38,.21)*r))
            rod('Leader',p.lerp(top,rng.uniform(.52,.87)),v,.016*h,trunks,N=8,tip=.007)
            flutter.append(crown('Wet canopy',v,(.554*r,.584*r,.433*r),342,foliage))
    # Real ridge grids. Density fades into the sky without a single height clamp.
    for i,(col,summit) in enumerate(((0x3b593c,-1.24),(0x437166,-.66),(0x6f928a,-.023),(0x9fb5aa,.78))):
        matland=patina(mat('Tree line',col,.88,glow=.41+i*.34),.67,.29,.68,
             colors=(col,0x63805a if i<2 else 0xa1b39a))
        xx,yy=np.meshgrid(np.linspace(-12,23,306),np.linspace(-2.24,2.8,67))
        xx+=.16*np.sin(2.78*yy+.7*xx)
        def ridge(a,b,c):
            return (np.sin((xx+a)*b+.62*np.cos(yy*b*.9))+np.sin(yy*c+b+np.cos(xx*b)*1.21))*.5
        zz=(summit+.77*ridge(8*i,.75,1)+.47*np.sin(.77*xx+2.71*i)
           +.27*ridge(i,2.,1.91)+.114*ridge(i,5.4,4.14)+.076*ridge(i,9.46,7.11)
           +pr.standard_normal(xx.shape)*.038-.31*yy**2)
        points=np.stack([xx,yy+7.88+5.71*i,zz],axis=2)
        mesh('Gully',points.reshape(-1,3),grid(xx.shape[1],xx.shape[0],False),matland)
        if i<2:
            leaves=[mat('Tree group',t,.7,glow=.32+i*.57)
                    for t in ([0x263d30,0x35573d,0x688644] if not i else [0x4f7163,0x709075,0x829776])]
            for j in range(3,295,3):
                k=rng.randint(18,39)
                mid=points[k,j]
                if -.74<mid[0]<7.41:
                    crown('Distant fronds',mid,(.371,.42,.46),117,leaves)
    def step(t):
        for i,o in enumerate(flutter):
            gust=t*3.81-.274*o.location.x-.476*o.location.y
            o.rotation_euler.y=.052*sin(gust)+.018*sin(2.48*gust+i)
            o.rotation_euler.z=.039*sin(.7*gust+i)
    return step
