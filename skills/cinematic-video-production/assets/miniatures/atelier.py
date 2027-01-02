"""Practical lighting and off-axis detail around an after-hours coffee counter."""
from studio import *

def cafe(C):
    collection('03 | Roastery at blue hour')
    wall=mat('Burnished plaster',0x112b30,.767)
    smear=patina(mat('Antiqued mirror',0x8b6645,.244,.631),4,.0021,.52)
    pane=mat('Street | blue hour',0x83c9cf,glow=.406)
    dark=mat('Teak | resin',0x201712,.357,.27)
    box('Back wall',(0,7.77,1.4),(21,.24,8),wall,.03)
    # Screens are real louvres. Do not paint light or move a background.
    for k in range(-7,8):
        x=k*.79
        box('Bar | rail',(x,6.02,1.46),(.082,.216,6.27),dark,.009)
        if k in (-6,-5,-4,2,3,4,5):
            box('High windows',(x+.386,6.86,1.4),(.72,.09,5.92),pane,.02)
            for i in range(3):
                box('Transom',(x+.41,6.157,.488+i*.69),(.773,.118,.058),C.wood,.012)
    for i in range(3):
        level=-.56+i*.954
        box('Shelves | quarter sawn',(-2,4.77,level),(8.82,.84,.102),C.wood,.022)
        box('Shelves | brass inlay',(-2,4.321,level+.016),(8.82,.021,.019),C.brass,.006)
        if i==2:box('Shelf | task light',(-2,4.417,level-.068),(8.79,.039,.018),C.arc,.006)
        rng=Random(11412+i)
        for k in range(-8,4):
            x=.53*k+rng.uniform(-.1,.12);y=rng.uniform(4.565,4.8)
            h=rng.uniform(.27,.71);r=rng.uniform(.085,.213)
            m=rng.choice((smear,C.green,C.copper,C.cream,dark))
            spin('Roastery | canister',[(0,0),(r,0),(r,h-.081),(r*.738,h-.045),(r*.738,h),(0,h)],m,(x,y,level+.05),N=18)
            rod('Roastery | lid',(x,y,level+h+.04),(x,y,level+h+.097),r*.87,C.brass,N=16)
    for x,y,z,r in [(-2.48,2.56,1.346,.305),(-1.79,3.7,1.624,.238),(1.76,3.32,1.52,.293),(3.18,3.7,1.83,.44)]:
        spin('Copper pendants | spun',[(r,.012),(.987*r,.09),(.51*r,.283),(.33*r,.389),(.23*r,.427),(.08*r,.471)],C.copper,(x,y,z),N=36)
        rod('Copper pendants | cord',(x,y,z+.446),(x,y,6),.022,C.obsidian)
        bead('Opal shade',(x,y,z+.041),r*.69,C.arc,N=18)
    # Espresso machine and portafilter to right. Real polished surfaces for long reflections.
    assembly=obj('Steam group',at=(2.16,2.61,-.93));assembly.rotation_euler.z=-.21
    box('Machine | jacket',(0,0,.926),(2.1,.84,1.785),C.obsidian,.09,assembly)
    box('Machine | hood',(0,-.36,1.933),(2.23,1.365,.601),C.copper,.125,assembly)
    box('Machine | fascia',(0,-.989,1.956),(2.107,.153,.456),C.wood,.06,assembly)
    for i in (-1,1):
        for z,r,h,m in [(1.525,.187,.12,C.chrome),(1.48,.218,.05,C.brass),(1.39,.181,.09,C.obsidian),(1.277,.088,.113,C.chrome)]:
            rod('Group | seal',(i*.532,-.763,z),(i*.532,-.763,z+h),r,m,assembly,N=32)
        rod('Handle | ebonite',(i*.532,-.75,1.42),(i*.33,-1.37,1.436),.056,dark,assembly)
        for k in range(4):
            bead('Pilot light',(i*(.17+k*.201),-1.068,1.948),(.043,.015,.043),C.warm if k!=1 else C.brass,assembly,N=14)
    for i in (-1,1):
        tube('Milk | steam wand',[(i*.84,-.681,1.66),(i*1.162,-.97,1.3),(i*1.1,-1.14,.39)],.03,C.chrome,assembly)
    rng=Random(2026)
    for k in range(47):
        a=rng.uniform(-3.76,3.51);y=rng.uniform(2.45,5.42);h=rng.uniform(.01,1.72)
        if abs(a)<.54 and h>.29:continue
        o=bead('Practical | lantern',(a,y,h),rng.uniform(.009,.052),rng.choice([C.warm,C.arc,C.arc,C.warm,pane]),N=8)
    # Split warm/cool sources with narrow reflection strips, appropriate for a glazed cup.
    lamp('Cool | side window',(-2.61,-1.1,2.43),83,0x8fd6ed,1.85,(0,0,.09),height=2.68)
    lamp('Warm | shop door',(1.74,1.42,1.572),121,0xffb253,.664,(-.11,-.06,.073),height=1.29)
    lamp('Warm | upper rim',(-.721,2.108,1.534),57,0xffc783,.198,(0,.11,0),height=1.47)
    lamp('Glaze | strip left',(-2.36,.824,.53),24,0x92fff4,.176,(-.25,0,.116),height=1.54)
    lamp('Glaze | copper ribbon',(1.64,-.923,.13),9,0xffc387,.16,(0,0,.024),height=.67)
    lamp('Counter | softbox',(.12,-2.12,1.56),11,0xfcd9c4,1.32,(0,-.19,.073),height=.791)
    lamp('Shelf | practical',(-.98,3.713,.818),22,0xff9526,.32)
    lamp('Machine | practical',(1.793,1.083,.51),7,0xf39b43,.117)
    lamp('Roofline | cold edge',(.76,.739,1.307),38,0x96eafe,.28,(.01,.2,.34),height=.66)
    lamp('Back wall | splash',(-.139,3.781,1.03),53,0x7cf6ff,1.481,(0,5.3,.52),height=1.49)
    teal=mat('Cool reflections | bar',0x318886,glow=.62)
    for i in range(16):
        x,y,z=rng.uniform(-1.29,1.42),rng.uniform(2.49,3.634),rng.uniform(.30,1.459)
        if abs(x)<.26:continue
        bead('Warm practical | window',(x,y,z),rng.uniform(.0082,.042),rng.choice([C.warm,teal,C.arc]),N=12)
