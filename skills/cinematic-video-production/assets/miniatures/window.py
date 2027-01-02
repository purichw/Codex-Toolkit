import pace
"""Camera, aperture and correspondence to a moving carriage. This standalone rig ends at the window."""
from studio import *
import json,os
from pathlib import Path
from arrive import gate
pack=json.loads(Path(__file__).with_name('witness.json').read_text())
design=pack['03_COPPER_WINDOW']; plan=pack['04_CAMERA_ARRIVAL']
def monotone(table,x):
    xs,ys=map(np.asarray,zip(*table))
    i=max(0,min(len(xs)-2,int(np.searchsorted(xs,x)-1)))
    h=np.diff(xs);sec=np.diff(ys)/h
    m=[sec[0]]
    for j in range(1,len(sec)):
        a=2*h[j]+h[j-1]
        b=h[j]+2*h[j-1]
        m.append(0 if sec[j]*sec[j-1]<=0 else (a+b)/(a/sec[j-1]+b/sec[j]))
    m.append(sec[-1])
    t=sat((x-xs[i])/h[i])
    return ys[i]+t*t*(3-2*t)*(ys[i+1]-ys[i])+h[i]*t*(1-t)*((1-t)*m[i]-t*m[i+1])
def curve(pts,t):
    pts=[V(p) for p in pts]
    if len(pts)==3:pts.insert(1,(pts[0]+pts[1])*.5)
    u=1-t
    return pts[0]*u**3+3*pts[1]*u*u*t+3*pts[2]*t*t*u+pts[3]*t**3
class Portal:
    def __init__(self,C,scene,cam,city):
        self.scene,self.camera,self.road=scene,cam,city.road
        self.service=city.arrival if os.getenv("SERVICE","1")=="1" else None
        collection('11 | Through the window')
        self.pane=[o for o,i,k in city.road.lit if (i,k)==(1,3)][0]
        self.cabin=None
        if os.getenv('CABINS','0')=='1':
            from saloon import Cabin
            self.cabin=Cabin(self.road,self.pane)
            collection('11c | The copper aperture')
        self.port=obj('Window | outside',at=(0,-.00123,0),par=self.pane)
        frame=self.port
        bronze=patina(mat('Express | hammered copper',design['copper'],design['roughness'],design['metallic']),2129,.0000081,.35,aniso=(.28,1.2,1))
        shadow=mat('Express | gasket',0x071712,.469)
        driverless=mat('Express | aluminium',0x5b635d,.276,.88)
        def oval(w,h,r):
            pts=[]
            for k in range(4):
                a=k*pi/2
                x0=(w/2-r)*(1 if k==0 or k==3 else -1)
                z0=(h/2-r)*(1 if k<2 else -1)
                for j in range(14):
                    th=a+(pi*.5)*j/13
                    pts.append((x0+r*cos(th),z0+r*sin(th)))
            return pts
        def ring3D(name,profiles,material):
            verts=[]
            for w,h,r,y in profiles:
                verts.extend([(x,y,z) for x,z in oval(w,h,r)])
            mesh(name,verts,grid(56,len(profiles)),material,frame)
        ring3D('Window | moulded trim',[(.02071,.0214,.0024,.0006),
            (.02032,.0211,.0024,-.00151),(.02002,.02082,.0025,-.00168),(.01967,.02031,.00247,-.00172),
            (.01784,.01812,.00221,-.00174),(.01722,.01763,.0018,-.00157),(.01707,.01738,.0017,-.00141),
            (.0168,.01723,.00149,-.000312),(.01672,.0171,.00148,.0006)],bronze)
        ring3D('Window | seal',[(.01714,.01741,.00182,-.00142),(.01644,.01683,.00142,-.00129),
                 (.01631,.01672,.00142,-.00121),(.0163,.0167,.00141,.0004)],shadow)
        for s in [-1,1]:
            for i in (-1,1):
                p=(.00912*s,-.00183,.00861*i)
                rod('Window | rivet',p,V(p)+Y*.00033,.000276,driverless,frame,9)
                cap=box('Window | pin',(p[0],p[1]-.000043,p[2]),(.000325,.000025,.000069),shadow,0,frame)
                cap.rotation_euler.y=.57*s
        # The film used a second camera in this aperture. The portable rig
        # carries a real dial under the blades, so no external plate is needed.
        from instrument import Dial
        hole=mat('Cabin | night enamel',0x082839,.41,.34,glow=.54)
        def panel(name,depth,material):
            p=[(x,depth,z) for x,z in oval(.01679,.01716,.00151)]
            return mesh(name,p,[tuple(range(len(p)))],material,frame,False)
        self.back=panel('Window | reveal',.00034,hole)
        self.dial=Dial(frame,True)
        self.dial.root.scale=(.00642,)*3
        self.dial.root.rotation_euler.x=pi*.5
        self.dial.root.location=(0,.00029,0)
        self.lattice=[]
        amber=mat('Express | opaline iris',0xffdc89,.326,.19,glow=2.61,coat=.338)
        if self.cabin:
            self.amber_day=amber
            # Each blade is an opal light. A reflection starts at centre and
            # spreads to the outer blades when the tray reaches its detent.
            # Until then it reads as another dark pane in the carriage.
            amber=mat('Express | opal signal',0x173034,.228,.31,glow=.14,coat=.43)
            info=n(amber,'ObjectInfo')
            plug(amber,info.outputs['Color'],bs(amber).inputs['Emission Color'])
            colorDriven(amber,5.11)
            self.amber_signal=amber
        for i in range(14):
            x=(i-6.5)*.001201
            o=box('Express | vertical blind',(x,-.000484,0),(.001196,.00009,.01742),amber,.000026,frame)
            self.lattice.append(o)
        self.rain=[]
        dew=mat('Glass | rainfall',0xcdffff,.061,.022,trans=.82,coat=.237,ior=1.333)
        rng=Random(712242)
        for i,(pts,r) in enumerate(zip(design['rainPathsUV'],design['rainRadius'])):
            layer=obj('Window | rain path',at=(0,-.00103,0),par=frame)
            thick=bead('Glass | receding contact line',(0,0,0),r,dew,layer,N=24)
            marks=[]
            for j in range(14):
                u=(j+.1)*.067
                x,z=curve(pts,u)
                radius=r*rng.uniform(.098,.347)
                g=bead('Glass | pendant',(x+rng.uniform(-.00005,.00005),0,z),(radius,.57*radius,1.1*radius),dew,layer,N=11)
                marks.append((u,g))
            self.rain.append((pts,r,thick,marks))
        for i in range(86):
            x,z=rng.uniform(-.008,.008),rng.uniform(-.0081,.0081)
            if abs(x)<.002 and abs(z)<.001:continue
            r=rng.uniform(.000019,.000179)*(.41+.81*abs(z)/.008)
            bead('Glass | point condensation',(x,-.00091,z),(r,.573*r,1.068*r),dew,frame,N=8)
        scene.render.film_transparent=False
        self.camera.data.clip_start=.00009
    def set(self,f):
        self.dial.step(-.69+1.34*gate(101,119,f),gate(107,118,f))
        if self.cabin:self.cabin.set(f)
        energy=[]
        for i,z in enumerate(self.lattice):
            if self.cabin:
                finish=self.amber_day if f<60 else self.amber_signal
                if z.data.materials[0]!=finish:z.data.materials[0]=finish
                d=abs(i-6.5)-.5
                ready=gate(65,72,f)
                spread=gate(91+.50*d,95+.54*d,f)
                pulse=gauss((f-94.91-.48*d)/2.33)
                tint=lin(0x29f3ec)
                lamp=2.61*(1-ready)+ready*(.038+.965*spread+2.318*pulse)
                white=lin(0xffdc89)
                c=[x+(y-x)*ready for x,y in zip(white[:3],tint[:3])]
                z.color=(*c,lamp/5.11)
                energy.append(lamp)
            u=gate(91+abs(i-6.5)*.745,106+abs(i-6.5)*.925,f)
            z.rotation_euler.z=(1 if i>6 else -1)*1.56*u
            # Follow the guide inside the housing as the slats retract.
            z.location.y=-.000484-.00048*u
            z.scale.x=1-.95*gate(.53,.987,u)
            z.hide_render=(u>.998)
        for i,(points,r,drop,tails) in enumerate(self.rain):
            phase=gate(81+i*4,110+i*.13,f)
            x,z=curve(points,phase)
            if i!=2:z-=gate(110,118,f)*.00561
            drop.location=(x,.0,z)
            size=r*(1+.103*gate(109,111,f) if i==1 else 1)
            drop.scale=(size,.689*size,size*(1.092+.173*cos(f*.2)))
            drop.hide_render=i==0 and f>=110
            for u,o in tails:
                # The draining contact line collects its last few satellites.
                # Keep the upper track wet, push the gathering points down with
                # the leading drop, leave the actual clear centre of the lens free.
                if i<2 and u>.59:
                    z0=curve(points,u)[1]
                    o.location.z=z0-.00561*gate(109+(1-u)*11,117+(1-u)*3,f)
                o.hide_render=u>phase
        bpy.context.view_layer.update()
        camera=self.camera
        f=pace.camera(pace.now)
        origin=V(plan['C']);look=V(plan['target'])
        W=V(design['W'])
        norm=(W-origin).normalized()
        yaw=self.road.cars[1].rotation_euler.z
        delta=0 if f<=100 else yaw+.0535
        R=Matrix.Rotation(delta,3,'Z')
        if f>100:W=self.pane.matrix_world.translation
        # Keep the liquid event and the station on the same side of the lens.
        # Opening movement is a low lateral track, which settles on the drop.
        pre=1-sm(0,47,f)
        focus=V((-.108,-.48759,.315))
        H=.073-.049*(f-18)-.00086*(f-18)**2
        focus.z=.107+max(H,0)*.809
        center=look.lerp(focus,.384*pre)
        dist=monotone([(0,2.15),(18,2.621),(44,2.985),(61,2.844),(78,2.583),
                       (94,1.652),(100,.833),(106,.281),(111,.0973),(116,.0187),(119,.00329)],f)
        if self.service:
            # Let the audience read the second action inside the first. Exit
            # the wide composition after the silhouettes take shape. Ease
            # toward the valve and wait, in space, for the train to enter.
            dist=monotone([(0,2.15),(18,2.621),(44,2.985),(54,2.864),
                (61,2.448),(71,1.156),(78,.867),(86,.818),(94,.751),
                (100,.512),(106,.239),(111,.0973),(116,.043),(118,.0388),(119,.0386)],f)
        eye=W-(R@norm)*float(dist)+V((-.332*pre,-.048*pre,.148*pre))
        w=gate(89,111,f)
        # Look back toward the engine while preserving the line of the track.
        direction=(center-eye).normalized() if f<78 else R@((look-(V(design['W'])-norm*2.583)).normalized())
        if f>=78:direction=direction.lerp((R@norm),w).normalized()
        if self.service:
            # Small physical arc about the kiosk. The optical axis is
            # handed from the moving rim to the centre of the actual bay.
            arc=gate(48,74,f)*(1-gate(78,97,f))
            eye+=V((-.109*arc,.013*arc,.021*arc))
            if os.getenv("HOT","0")=="1":
                # A shallow crane move to see over the cup just as the pour
                # finishes. Descend onto the window's axis before the iris.
                eye+=V((0.,0.,.184*gate(49,75,f)*(1-gate(79,103,f))))
            rim=self.service.sled.matrix_world@V((0.,0.,.0675))
            hand=gate(50,74,f)
            hold=monotone([(48,.63),(70,.798),(77,.774),(87,.596),(94,.510),
                           (100,.324),(106,.086),(111,0),(119,0)],f)
            target=(R@norm).lerp((rim-eye).normalized(),float(hold)).normalized()
            direction=(center-eye).normalized().lerp(target,hand).normalized()
            if os.getenv("HOT","0")=="1":
                # Keep the approaching carriage just inside the lower third,
                # passing attention from the filling cup to its matching bay.
                a=.057*gate(69,89,f)*(1-gate(92,105,f))
                flat=math.hypot(direction.x,direction.y)
                elev=atan2(direction.z,flat)-a
                direction=V((direction.x*cos(elev)/flat,direction.y*cos(elev)/flat,sin(elev)))
        aim(camera,eye,eye+direction)
        # Racking focus and physically closing the iris only in the presentation.
        focusDist=(focus-eye).length
        village=(V((-.108,-.305,.186))-eye).length
        camera.data.dof.focus_distance=(1-w)*((1-sm(29,55,f))*focusDist+sm(29,55,f)*village)+w*max(.001,dist-.002)
        camera.data.dof.aperture_fstop=1.72+4.3*gate(72,97,f)+84*gate(97,115,f)
        if self.service:
            # Approximate a split focus while both the cup and window matter.
            # Rack to the glass in dioptres, so the close frame never lingers
            # in defocus when the housing passes the edges of the picture.
            ref=max(.001,(rim-eye).dot(direction))
            final=max(.001,(W-eye).dot(direction)-.002)
            lock=gate(81,101,f)
            measured=1/((1.-lock)/ref+lock/final)
            value=camera.data.dof.focus_distance
            camera.data.dof.focus_distance=value+(measured-value)*hand
            camera.data.dof.aperture_fstop=1.72+1.56*gate(49,71,f)+18.72*gate(76,94,f)+68.02*gate(97,115,f)
        record=dict(dolly_m=dist,window_yaw=yaw,sled_aim=list(W),window_open=w)
        if energy:record.update(opal_inner=energy[6],opal_outer=energy[0])
        return record
