"""The morning run. Fixed 36 mm gate. Z up, metres, 30 Hz.
Risk: the load must hang below the two tracked sheaves and clear the deck
at F0/25/59. Against F0829 look for physical support before adjusting glow.
F2500 and village: separate successive ridges, softer distant settlements.
"""
from studio import *
def build(scene,camera,options):
    collection('01 | Summit shed')
    scene.render.film_transparent=True
    scene.render.image_settings.color_mode='RGBA'
    scene.cycles.max_bounces=4
    scene.cycles.diffuse_bounces=1
    scene.cycles.transparent_max_bounces=8
    scene.view_settings.exposure=-.28
    camera.data.lens=36
    camera.data.dof.aperture_fstop=5.6
    aim(camera,(7.4,-12.25,3.48),(2.94,0,1.18))
    bg=scene.world.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value=lin(0xb4d7ff);bg.inputs['Strength'].default_value=.66
    sun=bpy.data.lights.new('First light','SUN')
    sun.energy=8.3;sun.color=lin(0xffc47e)[:3];sun.angle=.047
    pose(obj('First light',sun),(4,8,2.95),(0,0,0))
    lamp('Rose horizon',(6,4,3.5),540,0xffbb80,8,(2,0,2),height=1.12)
    lamp('Sky strip',(0,-6,6.4),335,0xd4ebff,7,(1,0,2),height=1.8)
    lamp('East',(9,-.73,4.8),700,0xffc681,3,(2,0,2),height=5)
    bronze=mat('Warm galvanized brass',0xe7b36a,.28,.79)
    steel=mat('Blacked steel',0x243341,.31,.61)
    tyre=mat('Seals',0x101826,.5)
    chrome=mat('Aluminium',0xb7c6cc,.22,.86)
    timber=patina(mat('Cedar',0x7f3823,.59),4,.003,.45,(2,3,.2),colors=(0x421f16,0xcb8249))
    shade=mat('Forest enamel',0x134348,.37,.44)
    slab=patina(mat('Cut basalt',0x565465,.77),7,.021,.4,(1,1,2),colors=(0x242835,0x827969))
    bark=patina(mat('Layered gneiss',0x555766,.74),2.5,.086,.78,(1,1,4),colors=(0x1a2029,0x777169))
    warm=mat('Platform light',0xffac55,.27,glow=4.35)
    cream=mat('Porcelain',0xf4e1ba,.26,.16,coat=.37)
    red=mat('Rowan lacquer',0xd32b18,.21,.24,coat=.72)
    glass=mat('Blue smoked safety glass',0x224453,.106,.17,coat=.55)
    # Two-way glass. Thin glazing in front of a real empty bench and jambs.
    mix=n(glass,'MixShader');clear=n(glass,'BsdfTransparent')
    clear.inputs[0].default_value=lin(0xaad5dc);mix.inputs[0].default_value=.57
    plug(glass,bs(glass).outputs[0],mix.inputs[1]);plug(glass,clear.outputs[0],mix.inputs[2])
    plug(glass,mix.outputs[0],glass.node_tree.nodes.get('Material Output').inputs[0])
    from escarpment import cliff, anchor
    cliff(bark,bronze,steel,slab)
    box('Deck',(-2.71,0,-.255),(6.03,5.55,.46),slab,.048)
    box('Foundation',(-2.72,0,-.497),(5.98,5.5,.092),steel,.012)
    for i in range(17):
        y=-2.64+.329*i
        box('Sill',(.315,y,-.113),(.051,.307,.144),bronze if i%2 else steel,.005)
    for sign in (-1,1):
        for i in range(3):
            x=-1.16-1.82*i;y=2.11*sign
            box('Cedar pier',(x,y,2.31),(.315,.33,4.67),timber,.018)
            box('Foot',(x,y,.18),(.39,.394,.41),steel,.028)
            for h in (.32,3.94,4.12):
                box('Band',(x,y,h),(.364,.378,.069),bronze,.005)
            rod('Knee bracket',(x,y,3.34),(x+.97,y,4.58),.105,timber,N=6)
        box('Fascia',(-2.45,sign*2.2,4.59),(6.81,.32,.32),timber,.018)
        for i in range(12):
            x=-4.2+i*.404
            rod('Baluster',(x,sign*2.56,0),(x,sign*2.56,1.04),.029,steel)
        for h in (.34,.7,1.04):
            rod('Handrail',(-4.2,sign*2.56,h),(.25,sign*2.56,h),.04,bronze if h>1 else steel)
        for i in range(6):
            x=-2.25+i*.41
            box('Safe edge',(x,sign*1.23,-.009),(.35,.11,.04),cream,.005)
    box('Cedar roof',(-2.38,0,4.92),(7.24,5.54,.324),shade,.045)
    box('Copper return',(-2.36,0,4.825),(7.278,5.57,.065),bronze,.009)
    for i in range(8):
        box('Joist',(.81-i*.599,0,4.72),(.162,5.36,.224),timber,.014)
    for i in range(18):
        box('Office boards',(-2.11,-2.2+i*.257,2.32),(.23,.251,4.6),timber,.018)
    for y in (-1.49,-.77,0,.77,1.49):
        box('Jamb',(-1.94,y,2.03),(.124,.67,1.44),shade,.013)
        box('Window',(-1.845,y,2.03),(.065,.562,1.29),warm,.01)
        box('Divider',(-1.794,y,2.17),(.062,.63,.063),timber,.009)
    lamp('Platform glow',(-1,0,3.29),62,0xffa65f,1.1)
    rod('Signal post',(.14,-2.56,0),(.14,-2.56,2.01),.04,steel)
    box('Signal case',(.14,-2.56,1.846),(.27,.215,.538),steel,.056)
    go=mat('Clear',0x064532,.23,glow=.03)
    stop=mat('Hold',0x581206,.23,glow=4.0)
    bs(go).inputs['Emission Color'].default_value=lin(0x12ffa4)
    bs(stop).inputs['Emission Color'].default_value=lin(0xff4510)
    for i,m in enumerate([stop,go]):
        z=1.966-.225*i
        rod('Lens rim',(.14,-2.63,z),(.14,-2.708,z),.099,bronze)
        bead('Lens',(.14,-2.706,z),(.078,.037,.078),m)
    collection('02 | Ropeway')
    from span import Span
    end=3.77*(59/30-.105-.825/2)
    def target(x):return 3.82-(.061+.014*end)*x+.0045*x*(x-end)
    path=Span((-3.,target(-3.)),(16.,target(16.)),.0045*19*19/4)
    cable=path.z
    anchor(cable,steel,bronze,timber)
    start=path.carriage(0.,.792,.165,.163)
    tube('Carrying rope',[(u,0,cable(u)) for u in np.linspace(-3,16,160)],.029,steel)
    tube('Hauling rope',[(u,0,cable(u)-.178) for u in np.linspace(-3,16,160)],.013,tyre)
    carriage=obj('Bogie')
    wheels=[]
    for a in (-.396,.396):
        wheel=obj('Wheel',(None),at=(a,0,.163),par=carriage);wheels.append(wheel)
        rod('Sheave',(0,-.081,0),(0,.081,0),.136,steel,wheel,N=32)
        rod('Guide lip',(0,-.083,0),(0,-.074,0),.157,bronze,wheel,N=32)
        rod('Hub',(0,-.094,0),(0,-.085,0),.115,tyre,wheel,N=26)
        for v in range(4):
            a2=v*pi/2
            rod('Spoke',(0,-.1,0),(.1*sin(a2),-.1,.1*cos(a2)),.015,chrome,wheel)
        rod('Axle',(0,-.179,0),(0,-.09,0),.051,chrome,wheel)
        rod('Fork',(a,-.146,.165),(a*.7,-.146,-.158),.043,steel,carriage)
    box('Floating grip',(0,-.123,-.149),(.895,.153,.13),steel,.032,carriage)
    rod('Trunnion',(0,-.223,-.15),(0,.2,-.15),.087,bronze,carriage)
    mount=obj('Suspended hanger')
    cabin=obj('01 | Morning service',at=(0,0,-2.22),par=mount)
    for side in (-1,1):
        rod('Arm',(0,side*.146,0),(0,side*.146,-.78),.055,steel,mount)
        for side2 in (-1,1):
            rod('Brace',(0,side*.146,-.47),(side2*.63,side*.48,-1.084),.036,steel,mount)
    box('Mount',(0,0,1.305),(.37,.56,.284),steel,.035,cabin)
    # Rounded, tapered continuous coachwork with wraparound glazing.
    def wrap(name,profile,m):
        pts=[]
        for z,w,d,r in profile:
            for j,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
                for a in np.linspace(j*pi/2,(j+1)*pi/2,9):
                    pts.append(((w-r)*sx+r*cos(a),(d-r)*sy+r*sin(a),z))
        f=grid(36,len(profile))
        f += [tuple(reversed(range(36))),tuple(range(len(pts)-36,len(pts)))]
        return mesh(name,pts,f,m,cabin,False)
    wrap('Lower tub',[(-1.09,.91,.795,.19),(-1.046,.997,.847,.214),(-.95,1.08,.93,.23),(-.44,1.16,.996,.24),(-.395,1.153,.988,.24)],red)
    wrap('Rub rail',[(-1.074,.965,.828,.209),(-1.035,1.031,.888,.205),(-.986,1.053,.912,.23)],steel)
    wrap('Sun band',[(-.51,1.163,.996,.24),(-.43,1.171,1.004,.24)],cream)
    wrap('Weather seal',[(-.42,1.168,.998,.24),(-.366,1.175,1.007,.24)],tyre)
    wrap('View',[(-.371,1.15,.978,.236),(.887,1.075,.92,.226)],glass)
    wrap('Header',[(.861,1.09,.95,.22),(.92,1.118,.96,.229)],steel)
    wrap('Roof',[(.911,1.142,.99,.26),(.953,1.16,1.009,.265),(1.047,1.119,.959,.275),(1.12,.97,.803,.283)],cream)
    wrap('Roof vent',[(1.12,.723,.59,.15),(1.174,.675,.54,.15)],red)
    for side in (-1,1):
        for a in (-.84,0,.84):
            rod('Door mullion',(a,side*.987,-.373),(a*.938,side*.925,.907),.035,steel,cabin)
            rod('Chrome detail',(a,side*1.019,-.37),(a*.938,side*.963,.9),.009,chrome,cabin)
        for a in (-.68,.68):
            rod('Post',(side*1.148,a,-.388),(side*1.08,a*.95,.925),.042,steel,cabin)
        box('Empty bench',(0,side*.71,-.255),(1.68,.394,.147),timber,.035,cabin)
        rod('Handle',(side*.087,-.994,-.237),(side*.087,-.982,-.043),.015,bronze,cabin)
        for i in range(3):
            rod('Air vent',(side*(1.133-.011*i),-.31,-.62-.068*i),(side*(1.133-.011*i),.31,-.62-.068*i),.017,steel,cabin)
    for y in (-.68,.68):
        rod('Lamp shroud',(1.09,y,-.722),(1.163,y,-.722),.107,steel,cabin)
        rod('Running light',(1.162,y,-.722),(1.178,y,-.722),.078,warm,cabin)
    for x in (-.86,.86):
        box('Guides',(x,0,-1.115),(.089,1.455,.095),steel,.02,cabin)
    # A hand-painted rising sun disc and pinstripe on the door.
    rod('Disc',(0,-.94,-.704),(0,-.991,-.704),.155,cream,cabin,N=36)
    for x in (-1,1):
        rod('Stripe',(.19*x,-.978,-.701),(.802*x,-.978,-.701),.012,cream,cabin)
    def step(k):
        scene.frame_set(k)
        t=k/30
        u=max(0,t-.105)
        ramp=.825
        x=3.77*(u**2/(2*ramp) if u<ramp else u-ramp/2)
        pose_rail=path.carriage(x,.792,.165,.163)
        carriage.location=(pose_rail.x,0,pose_rail.z)
        carriage.rotation_euler.y=pose_rail.pitch_y
        mount.location=V(carriage.location)+carriage.rotation_euler.to_matrix()@V((0,0,-.15))
        # brief pull, then a damped counter-swing at the trunnion.
        pitch=.083*sin(3.55*u)*sm(0,.4,u)*exp(-.69*u)
        mount.rotation_euler.y=pitch
        for o,first,now in zip(wheels,start.contacts,pose_rail.contacts):
            o.rotation_euler.y=path.rotate(first,now,.136,.029)-(pose_rail.pitch_y-start.pitch_y)
        bs(go).inputs['Emission Strength'].default_value=.021+5.9*sm(1,5,k)
        bs(stop).inputs['Emission Strength'].default_value=4.4*(1-sm(0,3,k))
        bpy.context.view_layer.update()
        # Keep full RGBA frames. The moving shade crosses the static platform.
        return dict(contacts=pose_rail.contacts, parent_tilt=pose_rail.pitch_y,
                    wheel_centre=[list(roll.matrix_world.translation) for roll in wheels],
                    wheel_phase=[roll.rotation_euler.y for roll in wheels],
                    rope_x=x,rope_z=cable(x),tilt=pitch,centre_x=cabin.matrix_world.translation.x,
                    centre_z=cabin.matrix_world.translation.z,signal=sm(1,5,k))
    return step
