"""After the rain. Metres and 30 fps. A single shot, no imported imagery."""
from studio import *
from ground import Ground, rectangle
from lookdev import finish
from wet import timber, liquid, speckle

def build(scene,camera,options):
    rng=Random(42)
    collection('01 | The last wheel')
    wood=timber('Oiled teak',(0x3b1c12,0xa46835),damp=.64)
    bark=timber('Post end grain',(0x261915,0x81452b),'Z',.18)
    clay=speckle(finish('Unfired red clay',(0x783e2b,0xc6784e),(.214,.38),.062,.0035,.00021,
                         grain=(.65,.65,4.85),coat=.209),0x5d241b,270.,.72)
    slip=finish('Wet slip',(0xa5613b,0xcea178),(.24,.38),.035,.009,.00023,coat=.19)
    teal=timber('Indigo gate',(0x08272d,0x3d7b72),'Z',.19)
    iron=finish('Oxidised iron',(0x181615,0x454238),(.28,.58),.04,.007,.00039,metal=.695)
    gold=finish('Brass',(0x874422,0xf9b364),(.14,.32),.064,.007,.00014,metal=.898)
    green=speckle(finish('Celadon',(0x113637,0x538b7a),(.18,.29),.157,.012,.00023,coat=.69),
                   0x183834,186.,.689)
    dry=finish('Bisque',(0x964b26,0xebaa6b),(.62,.82),.05,.009,.00033)
    milk=speckle(finish('Fired porcelain',(0xb29973,0xffecbb),(.185,.305),.06,.004,.000086,
                          coat=.56),0x593429,158.,.689)
    earth=finish('Clay bank',(0x231917,0x996843),(.29,.61),.41,.054,.005,grain=(1.,1,2),coat=.06)
    wet=liquid()
    moss=finish('Grass',(0x273719,0xa4a654),(.39,.76),.52,.089,.003)
    wx,wy=-.32,0
    rod('Oak axle',(wx,wy,0),(wx,wy,.54),.147,bark,N=48)
    spin('Slip tray',[(0,.36),(.34,.39),(.381,.53),(.379,.551),(.36,.554),(.335,.476),(.17,.47)],green,(wx,wy,0))
    ring('Rim',.37,.009,.549,milk,obj('Tray pivot',at=(wx,wy,0)))
    hub=obj('Wheel axle',at=(wx,wy,.565))
    spin('Throwing board',[(.01,-.072),(.293,-.072),(.306,-.061),(.306,-.006),(.302,0),(.295,0),(0,0)],wood,par=hub)
    for r in (.155,.181,.242,.28):
        ring('Slip groove',r,.00079,.00025,slip,hub,N=100)
    for i in range(36):
        a=rng.uniform(0,tau); r=rng.uniform(.12,.298)
        length=rng.uniform(.04,.92)
        tube('Clay smear',[(r*cos(q),r*sin(q),.0001) for q in np.linspace(a,a+length,20)],rng.uniform(.0009,.0035),slip,hub,res=1)
    for i in range(5):
        a=i*tau/5
        bead('Bat pin',(.3025*cos(a),.3025*sin(a),-.033),.009,gold,hub)
    # A thrown pot has a continuous wall, slightly pulled-up lip and real grooves.
    def profile(z):
        return .103+.069*gauss((z-.172)/.111)-.033*gauss((z-.342)/.055)+.013*gauss((z-.407)/.016)
    def pot(name,at,scale,m,par=None,fresh=False):
        n=116 if fresh else 46
        zs=np.linspace(0,.409,166 if fresh else 48)
        outer=[(profile(z),z) for z in zs]
        wall=[(0,0),(.08,0)]+outer+[(.112,.414),(.107,.416),(.102,.414)]+[(r-.013,z) for r,z in reversed(outer[7:])]+[(0,.025)]
        points=[]
        for r,z in wall:
            for i in range(n):
                a=tau*i/n
                p=r+(.00028*sin(z*373-a)+.00057*sin(z*117+a)+.0017*cos(3*a+.5))*(r>.05)
                lip=sm(.3,.416,z)*(.0052*sin(2*a+.49)+.0024*sin(5*a)) if fresh else 0
                points.append((p*cos(a),p*sin(a),z+lip))
        cup=mesh(name,points,grid(n,len(wall)),m,par,at=at)
        cup.scale=(scale,scale,scale)
        return cup
    thrown=pot('Still wet',(0,0,0),1,clay,hub,True)
    for i in range(4):
        a=-.95+i*.057
        pts=[]
        for u in np.linspace(0,1,31):
            z=.27-.011*i-.053*sin(u*pi*.73)
            q=a+u*.83
            pts.append(((profile(z)+.0016)*cos(q),(profile(z)+.0016)*sin(q),z))
        tube('Slip comb',pts,.0016,slip,thrown,res=2)
    for a in (-2.6,.48,2.45):
        z=.374
        pts=[]
        for u in np.linspace(0,1,32):
            q=a+.37*u
            h=z-u*.092
            pts.append(((profile(h)+.002)*cos(q),(profile(h)+.002)*sin(q),h))
        tube('Thumb trail',pts,.00215,slip,thrown)
    collection('02 | Threshold')
    xs=np.linspace(-4,5,109);ys=np.linspace(-3,8,122)
    def height(x,y):
        z=-.11-.041*x-.096*max(y-1.7,0)**1.57+.041*sin(2.4*x+1.6*y)+.017*cos(3.1*y-.76*x)
        d=((x-.57)/.69)**2+((y-1.79)/.48)**2+.115*cos(x*11+y*14)
        return (1-sm(1.35,2.15,d))*(-.167+.094*min(1.,d))+sm(1.35,2.15,d)*z
    zs=[[height(x,y) for x in xs] for y in ys]
    g=Ground(xs,ys,zs)
    v=[(x,y,zs[j][i]) for j,y in enumerate(ys) for i,x in enumerate(xs)]
    tris=[]
    for j in range(len(ys)-1):
        for i in range(len(xs)-1):
            a=i+j*len(xs);b=a+len(xs)
            tris.extend([(a,a+1,b),(b,a+1,b+1)])
    mesh('Crest',v,tris,earth)
    outline=rectangle(-.22,-.59,3.56,3.36)
    lo,hi=g.bounds(outline)
    floor=max(.013,hi+.022)
    pedestal=box('Stone foundation',(-.22,-.59,(floor+lo-.032)*.5),(3.56,3.36,floor-lo+.032),bark)
    report=g.inspect(outline,pedestal.location.z-pedestal.dimensions.z*.5,pedestal.location.z+pedestal.dimensions.z*.5)
    assert report['supported'],report
    boards=[]
    for i in range(20):
        board=box('Floor',(-.22,1.006-i*.168,floor+.014),(3.56,.165,.028),wood,.0028)
        boards.append(board)
    deck=floor+.028
    # The gate opens out. Its swing ends at the stop, its ring keeps moving.
    for x in (.044,1.296,-1.46):
        box('Jamb',(x,1.01,deck+1.25),(.136,.146,2.5),bark,.004)
        box('Shoe',(x,1.01,deck+.076),(.15,.155,.152),iron,.005)
    gate=obj('Return hinge',at=(1.223,1.032,deck+.03))
    for i in range(9):
        x=-.062-i*.122
        h=.634+.078*cos(pi*(i-4)/8)
        box('Wicket',(x,0,h/2),(.118,.037,h),teal,.0038,gate)
    for z in (.108,.558):
        box('Brace',(-.551,-.033,z),(1.097,.042,.076),wood,.005,gate)
        for x in (-1.042,-.53,-.064):
            bead('Nail',(x,-.056,z),.009,gold,gate)
    brace=box('Return brace',(-.551,-.030,.331),(1.01,.035,.067),wood,.004,gate)
    brace.rotation_euler.y=.389
    for z in (.14,.52):
        rod('Hinge',(0,0,z-.054),(0,0,z+.054),.026,iron,gate)
    box('Latch plate',(-.966,-.058,.495),(.104,.027,.155),iron,.007,gate)
    hook=obj('Door pull',at=(-.966,-.09,.54),par=gate)
    bead('Pin',(0,0,0),.025,gold,hook)
    loop=ring('Knocker',.067,.012,0,gold,hook,N=52)
    loop.rotation_euler.x=pi/2
    loop.location.z=-.066
    box('Timber stop',(.115,.949,deck+.57),(.061,.075,.15),bark,.003)
    for i in range(12):
        box('Back wall',(-.067-.131*i,1.042,deck+1.23),(.128,.048,2.46),bark,.004)
    for z in (.34,1.042,1.58):
        box('Kiln shelf',(-.732,.804,z),(1.426,.38,.047),wood,.005)
        for x in (-1.29,-.18):
            box('Shelf support',(x,.9,z-.074),(.064,.211,.105),bark,.003)
        for j,m in enumerate((green,dry,milk,dry,green)):
            if j==3 or (j==1 and z==.34):continue
            x=-1.277+j*.27
            p=pot('Drying', (x,.784,z+.0235),rng.uniform(.47,.75),m)
            p.scale.z*=(1.46,.82,.65,.5,1.34)[j]
            if j in (1,3):
                ring('Painted band',.168,.004,.195,gold,p,N=62)
    # Changes occur inside the planks' shader and leave the joints visible.
    from wet import tracked_timber
    steps=[]
    for i in range(5):
        x=.135+.119*i+.079*(-1)**i
        y=-.374+.322*i
        foot=obj('Tread',at=(x,y,deck))
        foot.rotation_euler.z=-.38+.143*(-1)**i
        steps.append(foot)
    floor_mat=tracked_timber(wood,steps)
    for board in boards:
        board.data.materials[0]=floor_mat
    # The bank intersects the level surface, so the shoreline follows the soil.
    box('Runoff',(.57,1.79,-.165),(1.28,.91,.107),wet)
    bx,by=.836,.51
    surface=deck+.141
    jar=spin('Rain bowl',[(0,0),(.092,0),(.1,.011),(.1,.021),(.164,.086),(.185,.151),(.183,.16),(.172,.161),(.156,.088),(.091,.035),(0,.027)],milk,(bx,by,deck))
    jar.data.materials.append(green)
    for face in jar.data.polygons:
        if face.index>=7*96:face.material_index=1
    foot=obj('Basin',at=(bx,by,deck))
    for rr,z0 in ((.113,.064),(.142,.082),(.169,.141)):
        ring('Slipware',rr,.00172,z0,milk,foot)
    ring('Glazed lip',.178,.006,.157,green,foot)
    ring('Glaze',.169,.004,.103,green,foot)
    ring('Glaze',.172,.002,.11,green,foot)
    n,m=80,64
    a=np.arange(n)[None,:]*tau/n
    r=np.linspace(.00005,.1697,m)[:,None]
    skin=np.stack((r*np.cos(a),r*np.sin(a),0*r+0*a),axis=2)
    # The outer wall meets the ceramic below its lip. Normals face the air.
    rings=np.array([[.1703,-.011],[.158,-.055],[.094,-.104],[.061,-.111]])
    lower=np.stack([rings[:,0,None]*np.cos(a),rings[:,0,None]*np.sin(a),rings[:,1,None]+a*0],axis=2)
    pool=np.concatenate([skin,lower],axis=0)
    pool_faces=[tuple(reversed(face)) for face in grid(n,len(pool))]
    pool_faces.append(tuple(range(n)))
    pool_faces.append(tuple(reversed(range((len(pool)-1)*n,len(pool)*n))))
    fluid=mesh('Water',pool.reshape(-1,3),pool_faces,wet,at=(bx,by,surface))
    translucent=liquid('High surface tension',0xf2fbff,.033)
    drop=bead('Single eave drip',(bx,by,2.07),(.013,.013,.031),translucent)
    beads=[bead('Spray',(bx,by,0),.006,translucent,N=12) for j in range(7)]
    for j in range(16):
        a0=rng.uniform(0,tau)
        r0=rng.uniform(.187,.259)
        bead('Spill',(bx+r0*cos(a0),by+r0*sin(a0),deck),(.008,.017,.0031),translucent,N=10)
    from traces import furnish
    furnish(hub,gate,deck,wood,iron,gold,clay,green,milk,slip)
    collection('03 | After the rain')
    from hillside import hillside
    wind=hillside(g,bark,moss,deck)
    # An eave and a side wall cut the sky, leaving the doorway as a key.
    box('Shaded roof',(0,-.68,2.72),(4.36,3.72,.113),bark)
    box('Wind break',(-1.58,-.34,1.52),(.09,3.12,3.1),bark)
    box('Right post return',(1.49,.885,1.41),(.27,.26,2.71),bark)
    bg=scene.world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value=lin(0xe6eff4)
    bg.inputs['Strength'].default_value=1.184
    sun=bpy.data.lights.new('Clearing storm','SUN')
    sun.energy=8.91;sun.color=lin(0xffd987)[:3];sun.angle=.042
    pose(obj('Sun',sun),(2.81,5.38,2.89),(0,0,0))
    lamp('Left window',(-1.33,-.2,1.53),25,0xffc786,.37,(-.37,0,.71),height=1.45)
    lamp('Open doorway',(.97,.72,1.63),34,0xffe6bf,.43,(-.36,0,.72),height=1.16)
    lamp('Overcast',(.6,-1.5,2.3),19,0xb2d5ff,1.4,(0,.6,.7),height=1.8)
    lamp('Wet edge',(1.142,.902,.515),.836,0xe8efff,.054,(bx,by,surface),height=.133)
    lamp('Cool slit',(.011,-.764,1.53),3.64,0xcdf4ff,.082,(-.2,.04,.72),height=.79)
    scene.view_settings.exposure=-.371
    camera.data.lens=32
    camera.data.dof.aperture_fstop=2.28
    scene.cycles.max_bounces=8;scene.cycles.diffuse_bounces=2
    scene.cycles.transmission_bounces=6
    def step(k):
        scene.frame_set(k)
        wind(k/30.)
        t=k/30.;t0=26/30.;play=min(t,1.86)
        hub.rotation_euler.z=-6.4*play*(1.-.5*play/1.86)
        angle=1.32*max(0.,cos(min(t/t0,1.)*pi/2))
        age=max(0.,t-t0)
        angle+=.106*abs(sin(13*age))*exp(-7*age)
        gate.rotation_euler.z=-angle
        hook.rotation_euler.x=-.095-.083*cos(7*t)-.86*abs(sin(11.6*age))*exp(-3.4*age)
        # Ease camera time locally for the drop and its reflected wavefront.
        phase=.79*(t-41/30.)
        drop.hide_render=phase>0
        drop.location.z=surface+1.96-4.905*max(0.,phase+sqrt(1.96/4.905))**2
        drop.scale=(.017,.017,.013) if phase==0 else (.013,.013,.031)
        dt=max(0.,phase)
        wave=.014*sm(0,.052,dt)*np.sin(129*(r-.44*dt))*np.exp(-((r-.44*dt)/.06)**2-3.8*dt)
        jet=.077*gauss((dt-.093)/.052)*sm(0,.039,dt)*np.exp(-(r/.023)**2)
        pool[:m,:,2]=wave+jet+.0032*np.exp(-((r-.169)/.006)**2)
        fluid.data.vertices.foreach_set('co',pool.astype('f').ravel())
        fluid.data.update()
        for j,s in enumerate(beads):
            h=(.96+.24*cos(j*7.42))*dt-4.905*dt*dt
            s.hide_render=h<=0
            s.location=(bx+.59*dt*cos(j*.9),by+.59*dt*sin(j*.9),surface+h)
        u=sm(-.09,1.92,t)
        aim(camera,(-.092+.153*u,-1.685+.163*u,1.207-.137*u),(.023+.029*u,0,.735+.013*u))
        camera.data.dof.focus_distance=1.77+.686*sm(.19,.99,t)-.837*sm(1.51,1.986,t)
        bpy.context.view_layer.update()
        return dict(wheel=hub.rotation_euler.z,gate=angle,ring=hook.rotation_euler.x,slab=report,deck=deck,drop_age=phase,jet_height=float(jet.max()))
    return step
