import pace
"""Carriage interiors for the moving lens. All coordinates local to the welded shell.
Windows use hollow sides, recessed light wells, free swinging straps and thin glass.
The original registration pane remains the parent of the copper aperture.
"""
import bmesh
from studio import *

def cut_side(skin,side):
    # Two quads in each section of the rounded profile face the windows.
    bm=bmesh.new()
    bm.from_mesh(skin.data)
    columns=(11,12) if side==-1 else (23,0)
    cut=[f for f in bm.faces if len(f.verts)==4 and f.index%24 in columns
             and min(v.co.x for v in f.verts)>-.1101 and max(v.co.x for v in f.verts)<.083]
    assert len(cut) in (4,6),len(cut)
    bmesh.ops.delete(bm,geom=cut,context='FACES_ONLY')
    bm.to_mesh(skin.data);bm.free();skin.data.update()

def reflection():
    a=patina(mat('Cabin | hard coat',0x386575,.095,.47,coat=.64),415,.000014,.16,(1,.69,.46),roughness=(.049,.154))
    # One thin, curved sheet with a tinted transmitted ray and Fresnel return.
    f=n(a,'Fresnel');f.inputs['IOR'].default_value=1.53
    t=n(a,'BsdfTransparent');t.inputs['Color'].default_value=lin(0xc8e5df)
    blend=n(a,'MixShader');blend.inputs[0].default_value=.2
    m=n(a,'Math');m.operation='MULTIPLY_ADD';m.use_clamp=True
    m.inputs[1].default_value=.87;m.inputs[2].default_value=.16
    plug(a,f.outputs[0],m.inputs[0]);plug(a,m.outputs[0],blend.inputs[0])
    plug(a,t.outputs[0],blend.inputs[1]);plug(a,bs(a).outputs[0],blend.inputs[2])
    plug(a,blend.outputs[0],a.node_tree.nodes['Material Output'].inputs['Surface'])
    return a

def bulkhead(name,col,power):
    a=colorDriven(mat(name,0x1d2f31,.38,.238,glow=1),power)
    xyz=n(a,'TexCoord');src=n(a,'SeparateXYZ')
    plug(a,xyz.outputs['Generated'],src.inputs[0])
    ramp=n(a,'ValToRGB');e=ramp.color_ramp.elements
    e[0].color=lin(0x112029);e[1].color=lin(0x403a2d)
    for v,c in ((.24,0x456563),(.31,0x9dc5b4),(.36,0x476669),(.67,col),(.83,0xffe4bc),(.865,0xfff4dc),(.885,0x363126)):
        e.new(v).color=lin(c)
    plug(a,src.outputs[2],ramp.inputs[0])
    plug(a,ramp.outputs[0],bs(a).inputs['Emission Color'])
    return a

def pane_front(parent,x,side,a):
    points=[];faces=[]
    for j in range(4):
        for i in range(6):
            u,v=i*.4-1,j/1.5-1
            points.append((x+.0101*u,side*(.0399-.00027*u*u-.00021*v*v),.051+.0104*v))
            k=j*6+i
            if i*j:faces.append((k-7,k-6,k,k-1) if side==-1 else (k-7,k-1,k,k-6))
    return mesh('Sleeper | sky reflection',points,faces,a,parent)

def pendulum(omega,damp):
    # Track speed is a cubic smoothstep on departure and on braking. Integrate
    # the angular response at 240 Hz for deterministic subframe interpolation.
    q=v=0.;pose=[]
    for i in range(8*124):
        t=i/8-1;dt=1/240
        def accel(at,span,rate):
            u=sat((t-at)/span)
            return 6*u*(1-u)*rate*900/span
        a=.705*(accel(48,14,.0623)-accel(77,17,.0623)+accel(100,13,.0574))
        pose.append(q)
        v+=(-omega*omega*(sin(q)+a/9.81*cos(q))-2*damp*omega*v)*dt
        q+=v*dt
    return pose

class Cabin:
    def __init__(self,road,target):
        self.straps=[];self.keys=[];self.coves=[]
        collection('11b | Express - interior')
        far=[bulkhead('Cabin | seawater',0x92d4c6,2.45),bulkhead('Cabin | ivory',0xffc189,2.33)]
        glint=reflection()
        gasket=mat('Rubber | extrusion',0x0d2122,.351,.13)
        steel=patina(mat('Cabin | brushed alloy',0xa3a899,.274,.816,coat=.19),932,.000005,.17,(.1,1,12))
        trim=mat('Cabin | honey',0xc58b4f,.226,.755)
        hide=mat('Cabin | hide',0x285c59,.451,coat=.16)
        strap=mat('Cabin | dark saddle leather',0xc47641,.42)
        base=mat('Cabin | emerald laminate',0x123c38,.281,.216,coat=.315)
        liner=patina(mat('Cabin | walnut',0x653c20,.368,coat=.31),328,.000004,.19,(1,6,9),colors=(0x3f2413,0x855123))
        led=mat('Cabin | cove',0xffd298,.34,glow=3.2)
        guide=colorDriven(mat('Cabin | indication',0x95f9e3,.265,glow=1),4.6)
        curves=[pace.swing(10.1+i*.422,.176+.015*i) for i in range(5)]
        for k,parent in enumerate(road.cars):
            side=1 if k==3 else -1
            shell=next(z for z in parent.children if z.name.startswith('Streamliner | skin'))
            cut_side(shell,side)
            former=next(z for z in parent.children if z.name.startswith('Window band') and z.location.y*side>0)
            frame=former.data.materials[0]
            former.hide_render=True
            def put(name,x,y,z,w,d,h,a,r=0):
                return box('Sleeper | '+name,(x,side*y,z),(w,d,h),a,r,parent)
            for z in [.0383,.0637]:
                put('frame',-.015,.036,z,.181,.00636,.00562,frame,.00072)
            put('bottom lip',-.015,.03946,.03854,.178,.00062,.00043,steel,.00013)
            put('matte lip',-.015,.03961,.06147,.178,.00052,.00071,gasket,.00017)
            put('honey reveal',-.0146,.03942,.06428,.177,.00056,.00042,trim,.000105)
            put('seat deck',-.015,.022,.03765,.178,.029,.00238,base,.00039)
            put('ceiling',-.015,.021,.06356,.178,.031,.00273,liner,.00032)
            put('reading strip',-.015,.023,.06014,.171,.00113,.00093,led,.000245)
            put('roof edge',-.015,.0295,.06074,.171,.00134,.00074,steel,.00026)
            put('hand rail',-.015,.0329,.05835,.167,.00078,.00059,steel,.000235)
            light=lamp('Sleeper | shaded downlight',(-.016,side*.0352,.06003),.041,0xffd7a0,.158,
                        target=(-.016,side*.022,.0433),height=.0027,par=parent)
            self.coves.append((light,k))
            for ix in range(8):
                x=-.101+.024*ix
                if ix in (0,7):
                    x=-.1022 if ix==0 else .0692
                    put('terminus',x,.0349,.0505,.0068 if ix==0 else .01226,.00939,.0282,frame,.00094)
                else:
                    put('jamb',x,.036,.051,.00479,.00691,.0237,frame,.00065)
                    put('centre bead',x,.03945,.051,.00028,.00049,.02297,steel,.000079)
                put('flank stud',x-.00068,.02382,.050,.00197,.0247,.0237,liner,.0004)
            for pane,car,j in road.lit:
                if car!=k or pane.location.y*side<0:continue
                x=pane.location.x
                if pane!=target:
                    pane.data.materials[0]=far[(j+k//2)%2]
                    pane.location.y=.0108*side
                    pane.scale.x=1.249;pane.scale.z=1.295
                    pane_front(parent,x,side,glint)
                    for sign in [-1,1]:
                        put('seal',x+sign*.00983,.0397,.051,.0008,.00073,.02079,gasket,.000186)
                    put('seal',x,.03967,.04121,.01915,.00082,.00076,gasket,.00018)
                    put('kick',x,.01345,.04402,.022,.00147,.00182,liner,.00021)
                    put('rail',x-.0067,.021,.05056,.00051,.00053,.02341,trim,.000214)
                    if j not in (1,5):
                        for direction in (-1,1):
                            sx=x+direction*.00428
                            shoulder=put('seat',sx,.02794,.0431,.00721,.00237,.00877,hide,.00108)
                            shoulder.rotation_euler.x=-side*.12
                            put('headrest',sx,.02855,.04755,.00638,.0027,.00358,hide,.00127)
                            put('piping',sx,.02989,.04688,.00563,.00038,.00049,trim,.00013)
                        put('armrest',x,.03139,.04163,.00085,.00578,.00122,steel,.00033)
                    if j in (1,2,4,5):
                        shift=.00328*(1 if j%2 else -1)
                        pivot=obj('Cabin | strap pivot',at=(x+shift,.03285*side,.05835),par=parent)
                        box('Cabin | strap',(0,0,-.00159),(.00057,.00041,.00321),strap,.00014,pivot)
                        tube('Cabin | strap loop',[(0,0,-.00273),(-.00132,0,-.00449),(-.00117,0,-.00484),(.00117,0,-.00484),(.00132,0,-.00449)],.000284,trim,pivot,True,2)
                        self.straps.append((pivot,curves[(j+k)%5],-1 if k==3 else 1))
                else:
                    put('dark housing',x,.0302,.0507,.02024,.01628,.025,base,.00085)
                strip=put('underlight',x,.03978,.03736,.01454,.00032,.00028,guide,.000097)
                self.keys.append((strip,j,k))
                if j in (1,5):
                    put('track',x,.03949,.0329,.00082,.00088,.00894,gasket,.00024)
                    put('handle',x+.00189,.04032,.04493,.00034,.00034,.00332,steel,.00009)
                if j in (2,4):
                    for z in [.03442,.03149]:
                        put('crease',x,.03925,z,.0191,.0002,.00026,trim,.000085)
            for cx in (-.055,-.014,.027):
                for j in range(11):
                    put('vent',cx,.00338*(j-5),.08329,.0235,.00157,.00068,steel,.00019)
            if k in (1,2):
                for j in range(6):
                    put('concertina',.111+j*.00465,0,.04235,.00164,.057,.0456,gasket,.00078)
        self.set(0)
    def set(self,f):
        p=max((pace.now+1)*8,0)
        i=int(p);t=p-i
        for obj,curve,d in self.straps:
            obj.rotation_euler.y=d*((1-t)*curve[i]+t*curve[i+1])
        for light,k in self.coves:
            light.data.energy=.036*sm(53+k,63+k,f)*(1+.205*gauss((f-92-k)/6.7))
        for o,j,k in self.keys:
            power=sm(57,69,f)*(.27+.68*gauss((f-81-k*2-1.23*j)/3))
            if k==1:power+=gauss((f-94-1.6*abs(j-3))/2.4)
            o.color[3]=power
