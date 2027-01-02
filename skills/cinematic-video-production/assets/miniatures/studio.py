"""Ripple | small physical set, built afresh in a clean Blender file. Z up, camera on -Y."""
import bpy, numpy as np, math, os, time
from random import Random
from math import sin, cos, pi, tau, sqrt, radians, exp, atan2, asin
from mathutils import Vector, Matrix
V=Vector
X=Vector((1,0,0));Y=Vector((0,1,0));Z=Vector((0,0,1))
def sat(t):return min(1.,max(0.,t))
def sm(a,b,t):
    u=sat((t-a)/(b-a));return u*u*(3-2*u)
def gauss(a):return exp(-a*a)
def lin(c):
    def curve(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return tuple(curve(((c>>n)&255)/255) for n in (16,8,0))+(1.,) if isinstance(c,int) else tuple(c)+(1.,)*(4-len(c))
def mat(name,tint,rough=.4,metal=0,glow=0,coat=0,trans=0,ior=1.48):
    a=bpy.data.materials.new(name)
    if not a.use_nodes:a.use_nodes=True
    p=bs(a).inputs
    p['Base Color'].default_value=lin(tint)
    p['Roughness'].default_value=rough
    p['Metallic'].default_value=metal
    p['IOR'].default_value=ior
    p['Coat Weight'].default_value=coat
    p['Coat Roughness'].default_value=.128
    p['Transmission Weight'].default_value=trans
    if glow:
        p['Emission Color'].default_value=lin(tint)
        p['Emission Strength'].default_value=glow
    return a
def bs(a):return a.node_tree.nodes.get('Principled BSDF')
def n(a,kind,**opts):
    r=a.node_tree.nodes.new('ShaderNode'+kind)
    for k,v in opts.items():r.inputs[k].default_value=v
    return r
def plug(a,u,v):a.node_tree.links.new(u,v)
def patina(a,scale,dist,strength=.32,aniso=(1,1,1),colors=None,coordinate='Object',roughness=None):
    tex=n(a,'TexCoord')
    q=n(a,'VectorMath');q.operation='MULTIPLY'
    q.inputs[1].default_value=aniso
    plug(a,tex.outputs[coordinate],q.inputs[0])
    r=n(a,'TexNoise',Scale=scale,Detail=3.3,Roughness=.617)
    plug(a,q.outputs[0],r.inputs[0])
    if dist:
        b=n(a,'Bump',Strength=strength,Distance=dist)
        plug(a,r.outputs['Fac'],b.inputs['Height'])
        for k in ('Normal','Coat Normal'):plug(a,b.outputs[0],bs(a).inputs[k])
    if colors:
        c=n(a,'ValToRGB')
        c.color_ramp.elements[0].position=.19;c.color_ramp.elements[1].position=.81
        c.color_ramp.elements[0].color=lin(colors[0]);c.color_ramp.elements[1].color=lin(colors[1])
        plug(a,r.outputs['Fac'],c.inputs[0]);plug(a,c.outputs[0],bs(a).inputs['Base Color'])
    if roughness:
        f=n(a,'MapRange')
        f.inputs[1].default_value=.2;f.inputs[2].default_value=.8
        f.inputs[3].default_value=roughness[0];f.inputs[4].default_value=roughness[1]
        plug(a,r.outputs[0],f.inputs[0]);plug(a,f.outputs[0],bs(a).inputs['Roughness'])
    return a
def colorDriven(a,high=1):
    o=n(a,'ObjectInfo')
    m=n(a,'Math');m.operation='MULTIPLY';m.inputs[1].default_value=high
    plug(a,o.outputs['Alpha'],m.inputs[0]);plug(a,m.outputs[0],bs(a).inputs['Emission Strength'])
    return a
def obj(name,data=None,at=(0,0,0),par=None):
    z=bpy.data.objects.new(name,data)
    group.objects.link(z)
    if par is not None:z.parent=par
    z.location=at
    return z
def collection(name):
    global group
    group=bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(group)
    return group
def bevel(z,r,segments=3):
    if r:
        a=z.modifiers.new('Edge catch','BEVEL');a.width=r;a.segments=segments;a.harden_normals=True
    return z
def mesh(name,p,f,a,par=None,smooth=True,at=(0,0,0),r=0):
    data=bpy.data.meshes.new(name)
    data.from_pydata(p,[],f);data.update()
    if a:
        if not isinstance(a,(tuple,list)):a=(a,)
        for s in a:data.materials.append(s)
    if smooth:data.polygons.foreach_set('use_smooth',np.ones(len(data.polygons),dtype=bool))
    return bevel(obj(name,data,at,par),r)
def inst(z,at,scale=1,par=None):
    w=obj(z.name.split('.')[0],z.data,at,par)
    w.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
    return w
def box(name,at,dim,a,r=0,par=None):
    x,y,z=(j*.5 for j in dim)
    p=[(i*x,j*y,k*z) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
    return mesh(name,p,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)],a,par,False,at,r)
def grid(ncol,nrow,wrap=True):
    return [(i+j*ncol,(i+1)%ncol+j*ncol,(i+1)%ncol+(j+1)*ncol,i+(j+1)*ncol) for j in range(nrow-1) for i in range(ncol if wrap else ncol-1)]
def spin(name,profile,a,at=(0,0,0),par=None,N=96,mod=None):
    p=[((r if mod is None else r+mod(theta,z))*cos(theta),(r if mod is None else r+mod(theta,z))*sin(theta),z) for r,z in profile for theta in (i*tau/N for i in range(N))]
    return mesh(name,p,grid(N,len(profile)),a,par,True,at)
def bead(name,at,r,a,par=None,N=20):
    o=spin(name,[(cos(t),sin(t)) for t in np.linspace(-pi/2,pi/2,N//2+1)],a,at,par,N)
    o.scale=(r,)*3 if isinstance(r,(int,float)) else r
    return o
def ring(name,R,r,z,a,par=None,N=160,K=10):
    return spin(name,[(R+r*cos(t),z+r*sin(t)) for t in np.linspace(0,tau,K+1)],a,par=par,N=N)
def rod(name,start,end,r,a,par=None,N=16,tip=None):
    d=V(end)-V(start);k=r if tip is None else tip
    z=spin(name,[(0,0),(r,0),(r,.001*d.length),(k,.999*d.length),(k,d.length),(0,d.length)],a,start,par,N)
    z.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return z
def tube(name,pts,r,a,par=None,close=False,res=3):
    data=bpy.data.curves.new(name,'CURVE');data.dimensions='3D';data.resolution_u=2
    data.bevel_resolution=res;data.bevel_depth=r;data.use_fill_caps=True
    s=data.splines.new('POLY')
    s.points.add(len(pts)-1);s.points.foreach_set('co',np.c_[np.asarray(pts),np.ones(len(pts))].astype('f').ravel())
    s.use_cyclic_u=close;data.materials.append(a)
    return obj(name,data,par=par)
def lamp(name,at,power,tint,size,target=None,par=None,height=None):
    d=bpy.data.lights.new(name,'AREA' if target is not None else 'POINT')
    d.energy=power;d.color=lin(tint)[:3]
    z=obj(name,d,at,par)
    if target is not None:
        d.shape='RECTANGLE';d.size=size;d.size_y=height or size
        z.rotation_euler=(V(target)-V(at)).to_track_quat('-Z','Y').to_euler()
    else:d.shadow_soft_size=size
    return z
def pose(z,p,target):
    z.location=p;z.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
def aim(z,p,target):
    pose(z,p,target);z.data.dof.focus_distance=(V(target)-V(p)).length
def config(width,spp,threads,device):
    if not bpy.app.background or bpy.data.filepath: raise RuntimeError("start with a fresh Blender background process")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES';cy=s.cycles;rr=s.render
    rr.resolution_x=width;rr.resolution_y=width*9//16;rr.resolution_percentage=100
    rr.threads_mode='FIXED';rr.threads=threads;rr.fps=30;rr.fps_base=1
    rr.image_settings.file_format='PNG';rr.image_settings.color_mode='RGB';rr.image_settings.compression=14
    rr.use_persistent_data=True
    s.frame_start=0;s.frame_end=119
    cy.device='CPU'
    if device=='METAL':
        pref=bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type='METAL';pref.refresh_devices()
        for d in pref.devices:d.use=d.type=='METAL'
        assert any(d.use for d in pref.devices)
        cy.device='GPU'
    cy.samples=spp;cy.seed=8516;cy.use_animated_seed=False;cy.use_denoising=True
    cy.use_adaptive_sampling=False
    cy.max_bounces=6;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transmission_bounces=5;cy.transparent_max_bounces=6
    cy.volume_bounces=1;cy.volume_step_rate=1.37;cy.volume_max_steps=72
    cy.sample_clamp_indirect=3.7;cy.sample_clamp_direct=24
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=0
    w=bpy.data.worlds.new('Twilight | last light')
    w.use_nodes=True;s.world=w
    bg=w.node_tree.nodes['Background'];bg.inputs['Color'].default_value=lin(0x919da5);bg.inputs['Strength'].default_value=.19
    collection('00 | Cinematography')
    d=bpy.data.cameras.new('50 mm | 36 mm horizontal gate')
    d.lens=50;d.sensor_width=36;d.sensor_fit='HORIZONTAL';d.clip_start=.004;d.clip_end=100
    d.dof.use_dof=True;d.dof.aperture_fstop=1.79;d.dof.aperture_blades=9
    cam=obj('Ripple | camera',d);s.camera=cam
    aim(cam,(.217,-3.662,1.237),(0,-.041,.189))
    d.dof.focus_distance=3.479
    return s,cam
class Palette:
    def __init__(self):
        self.brass=patina(mat('Satin brass',0xe4ac62,.24,.92),129,.00011,.11,(.3,.3,5),roughness=(.139,.279))
        self.copper=patina(mat('Burnished copper',0xba693f,.237,.92),31,.0006,.13,colors=(0x773823,0xeaa267))
        self.chrome=mat('Polished rim',0xc6ccc4,.16,.94)
        self.obsidian=mat('Black nickel',0x2b373d,.265,.88)
        self.cream=mat('Ivory',0xf3ebd6,.29,coat=.41)
        self.green=patina(mat('Deep forest celadon',0x074539,.182,.075,coat=.56),34,.0017,.14,(1,1,.25),colors=(0x031f21,0x1c544f))
        self.slate=patina(mat('Wet stone',0x313737,.34,.044,coat=.13),76,.0013,.33,colors=(0x131c1f,0x50504f),roughness=(.21,.49))
        self.wood=patina(mat('Planed teak',0x7f482e,.27,.12,coat=.15),4.22,.0015,.32,(.73,13,3),colors=(0x2b1510,0xc57945),roughness=(.184,.43))
        self.warm=mat('Filament | tungsten',0xffb46a,glow=11)
        self.arc=mat('Maison | window glow',0xffdc91,glow=4)
        self.ember=colorDriven(mat('Energy | amber',0xffaf45,glow=1),5.4)
        self.lume=colorDriven(mat('Energy | jade',0x57fff8,glow=1),5)
