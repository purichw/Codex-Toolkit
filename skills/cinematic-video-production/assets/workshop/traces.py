"""Tools and traces, placed where the potter could actually reach them."""
from studio import *


def furnish(hub, gate, deck, wood, iron, brass, clay, glaze, cream, slip):
    rng=Random(431)
    fibre=patina(mat('Flax yarn',0xad854b,.88),90,.00014,.21,
                 colors=(0x633a27,0xc89d57))
    bristle=patina(mat('Brush hairs',0x442113,.69),39,.00023,.35,
                   colors=(0x231818,0x905331))
    # Ridges where the thrower held a wet sponge against the revolving bat.
    for j in range(86):
        u=rng.random()
        t=rng.uniform(-.4,1.37) if u<.7 else rng.uniform(0,tau)
        r=rng.uniform(.143,.284)
        d=rng.uniform(.00058,.0046)
        ob=bead('Clay fleck',(r*cos(t),r*sin(t),.001),(d,1.49*d,.57*d),slip,hub,N=8)
        ob.rotation_euler.z=t
    # Two hanging trimming knives and a loop tool. Binding thread obscures the join.
    for i in range(3):
        x=-1.02+i*.083
        rod('Pin',(x,.977,.928),(x,.858,.928),.0093,brass)
        bead('Stud',(x,.857,.928),.014,brass)
        eye=obj('Hanging loop',at=(x,.884,.903))
        loop=ring('Loop',.032,.0024,0,fibre,eye,N=25,K=5)
        loop.rotation_euler.x=pi/2
        length=[.176,.217,.135][i]
        rod('Handle',(x,.884,.88),(x,.884,.876-length),.013,wood)
        for k in range(7):
            ring('Bound linen',.014,.0015,-length-.023+.003*k,fibre,eye,N=20,K=4)
        base=.876-length
        if i==2:
            hoop=ring('Wire trimmer',.039,.0021,0,iron,eye,N=34,K=5)
            hoop.scale.x=.5;hoop.rotation_euler.x=pi/2
            hoop.location.z=-length-.061
        else:
            blade=box('Scraper',(x,.884,base-.054),(.028,.004,.124),iron,.0018)
            blade.rotation_euler.y=.082
    # A short stack of turned bowls left to dry in the open shelf bay.
    for level in range(3):
        center=(-.486,.79,1.07+.038*level)
        spin('Nested rice bowl',[(0,0),(.057,0),(.058,.012),(.105,.068),(.114,.088),
                                  (.112,.096),(.107,.096),(.104,.086),(.046,.016),(0,.015)],
             glaze if level==1 else cream,center,N=58)
        ring('Painted rim',.113,.0019,.089,clay,obj('Rim center',at=center),N=58,K=5)
    # Pin heads and iron straps receive the edge light.
    for h in [.14,.52]:
        box('Iron strap',(-.119,-.044,h),(.237,.017,.068),iron,.008,gate)
        for x in [-.027,-.128,-.209]:
            bead('Copper rivet',(x,-.056,h),.0094,brass,gate,N=12)
        rod('Hinge collar',(0,0,h-.051),(0,0,h-.029),.034,brass,gate)
    # A wet brush rests on the ledge, with a few drips immediately under the tip.
    p=V((1.219,.596,deck+.024))
    q=V((1.098,.297,deck+.025))
    d=(q-p).normalized()
    rod('Ash stem',p,q,.012,wood,N=20,tip=.016)
    rod('Ferrule',q,q+.044*d,.019,brass,N=20)
    rod('Tapered hairs',q+.044*d,q+.128*d,.024,bristle,N=21,tip=.003)
    for i in range(14):
        ofs=V((rng.uniform(-.016,.016),rng.uniform(-.011,.011),rng.uniform(-.004,.01)))
        rod('Brush end',q+.045*d+ofs,q+d*rng.uniform(.081,.134)+ofs*.41,.0014,fibre,N=5,tip=.0004)
    # Small crushed clay marks. The path between door, bowl and wheel stays open.
    for i in range(24):
        x=rng.uniform(.798,1.13); y=rng.uniform(.129,.271)
        r=rng.uniform(.0013,.0076)
        bead('Slip on step',(x,y,deck+.0001),(r*.59,r,r*.28),clay,N=8)
