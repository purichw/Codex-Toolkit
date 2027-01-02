"""Small driverless street shuttles, for the tracking city camera."""
from studio import *

def surface(name,rows,material,parent,wells=False):
    # Height, nose, tail, beam, corner exponent. Wheel wells recede into
    # the body just below the character line, on both sides of the cabin.
    n=72
    v=[]
    for z,front,back,r,power in rows:
        for i in range(n):
            t=tau*i/n
            c=cos(t);s=sin(t)
            x=(front+back)*.5+(front-back)*.5*math.copysign(abs(c)**power,c)
            y=r*math.copysign(abs(s)**power,s)
            if wells:y*=1-.31*(1-sm(.0185,.023,z))*(1-sm(.0108,.0151,abs(abs(x)-.0365)))
            v.append((x,y,z))
    f=grid(n,len(rows));f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
    return mesh('Transit | '+name,v,f,material,parent)

def make(C,root,colour,tyre,glass,bright,stop):
    surface('hull',[(.005,.049,-.049,.018,.59),(.008,.055,-.055,.024,.59),
        (.014,.058,-.057,.025,.53),(.021,.057,-.056,.026,.51),
        (.025,.053,-.052,.026,.56),(.026,.043,-.048,.025,.6)],colour,root,True)
    surface('continuous windshield',[(.024,.052,-.051,.024,.59),(.027,.049,-.05,.025,.6),
        (.032,.035,-.046,.0241,.56),(.039,.024,-.038,.0224,.632),(.0421,.013,-.032,.019,.66)],
        glass,root)
    surface('crown',[(.0401,.019,-.033,.021,.57),(.0418,.016,-.032,.021,.61),
        (.0438,.013,-.028,.017,.61),(.0443,.009,-.025,.014,.658)],colour,root)
    surface('solar canopy',[(.0433,.011,-.024,.014,.671),(.0446,.007,-.021,.012,.69)],glass,root)
    surface('sill',[(.0223,.056,-.056,.0261,.51),(.0237,.0558,-.055,.0263,.52)],C.obsidian,root)
    for s in (-1,1):
        pts=[(.049,.018*s,.025),(.038,.0236*s,.029),(.016,.021*s,.041)]
        tube('Transit | front pillar',pts,.00092,C.chrome,root,False,2)
        tube('Transit | doors',[(-.009,.025*s,.024),(-.012,.0223*s,.041)],.00109,C.obsidian,root,False,2)
        tube('Transit | windscreen pillar',[(-.042,.0214*s,.025),(-.028,.0206*s,.041)],.00137,colour,root,False,2)
        tube('Transit | window trim',[(.035,.0244*s,.0253),(.007,.0263*s,.0257),(-.019,.0262*s,.0257),(-.039,.0236*s,.0252)],.00062,C.chrome,root,False,2)
        tube('Transit | daytime arc',[(.0574,s*.004,.0201),(.0568,s*.012,.0204),(.0546,s*.018,.0205),
            (.0521,s*.0206,.0209),(.049,s*.0225,.0214)],.00101,bright,root,False,3)
        tube('Transit | stop', [(-.0564,0,.0194),(-.0556,.013*s,.0193),(-.0521,.0198*s,.0195),(-.045,.0233*s,.0202)],.00087,stop,root,False,3)
        tube('Transit | sideblade',[(-.024,.0257*s,.0123),(0,.02592*s,.0111),(.019,.0253*s,.0124)],.00072,C.brass,root,False,2)
    box('Transit | bumper',(.05783,0,.01445),(.00197,.031,.0043),C.obsidian,.00086,root)
    wheels=[]
    for x in [-.0365,.0365]:
        for s in [-1,1]:
            # Spin around vehicle-local Y, keeping the axle under the body.
            o=obj('Transit | hub bearing',at=(x,s*.023,.0106),par=root)
            wheels.append((o,s))
            rod('Transit | tread',(0,-.0034,0),(0,.0034,0),.0106,tyre,o,32)
            rod('Transit | alloy',(0,.0034*s,0),(0,.00371*s,0),.00735,C.chrome,o,24)
            rod('Transit | rotor',(0,.00374*s,0),(0,.00381*s,0),.00598,tyre,o,20)
            for j in range(3):
                q=box('Transit | spoke',(0,.00393*s,0),(.01347,.00024,.00134),C.chrome,.000118,o)
                q.rotation_euler.y=j*pi/3
            rod('Transit | cap',(0,.00409*s,0),(0,.00441*s,0),.0027,C.brass,o,14)
            tube('Transit | arch',[(x+.01143*cos(t),s*.026,.0106+.01143*sin(t))
                 for t in np.linspace(.05,pi-.05,19)],.00069,C.obsidian,root,False,2)
    return wheels
