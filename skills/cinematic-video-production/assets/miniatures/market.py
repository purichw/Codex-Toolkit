"""Ripple / four original miniatures for an emerging Thai market.

Blender 5.3.1, metres in local space, +Z vertical, façade to -Y.
Use market.build(kind, seed). Place/rotate/scale the returned .root.
Call .wake(0..1) once per frame. No keyframes, drivers, imported assets,
lights, camera, world or render-setting changes. All mesh data is local.
"""
from math import cos, sin, pi, tau, sqrt, radians
from random import Random
import bpy
from mathutils import Vector


# Scene-linear shading starts from these sRGB swatches. Cities share the
# same materials. The three lighting channels are carried by object colour.
_PALETTE = {
    # sRGB, perceptual roughness, metallic, surface family
    'bone': (0xD4C7B4, .75, 0, 'lime'),
    'chalk': (0xE8E1D2, .69, 0, 'lime'),
    'sand': (0xAD9981, .76, 0, 'lime'),
    'patina': (0x788780,.63,0,'lime'),
    'clay': (0xB96A4A,.76,0,'lime'),
    'pine': (0x144039,.36,.07,'grain'),
    'juniper': (0x2C5B51,.42,.04,'grain'),
    'lake': (0x226A60,.42,.08,'grain'),
    'oxide': (0x863B2A,.46,.04,'grain'),
    'teak': (0x925333,.42,0,'grain'),
    'walnut': (0x562B1E,.48,0,'grain'),
    'ebony': (0x261B17,.46,.01,'grain'),
    'iron': (0x23292A,.33,.64,''),
    'basalt': (0x413935,.64,0,'lime'),
    'shadow': (0x18120F,.56,0,''),
    'brass': (0xDCA459,.24,.86,''),
    'bronze': (0xA56A37,.32,.76,''),
    'copper': (0xC07343,.22,.84,''),
    'chrome': (0xC7CDC6,.19,.92,''),
    'porcelain': (0xF1E5C7,.25,.05,''),
    'glass': (0x1C332E,.13,.20,'glass'),
    'night': (0x183432,.19,.27,''),
    'canvas': (0xD4AC76,.67,0,'lime'),
    'stripe': (0x22443C,.68,0,'lime'),
    'umber': (0x5C3329,.72,0,'lime'),
    'tile0': (0x86503B,.71,.03,'lime'),
    'tile1': (0x90563D,.71,.02,'lime'),
    'tile2': (0x734137,.68,.03,'lime'),
    'tile3': (0xA16A4D,.71,.02,'lime'),
    'jade0': (0x293F3C,.68,.05,'lime'),
    'jade1': (0x3F534B,.64,.04,'lime'),
    'jade2': (0x2A443E,.68,.04,'lime'),
    'jade3': (0x3B554B,.68,.05,'lime'),
    'laterite': (0x825D47,.91,0,'rock'),
    'sandstone': (0x8F6C51,.91,0,'rock'),
    'aged': (0x704D39,.94,0,'rock'),
    'lithic': (0x452D25,.88,0,'rock'),
    'lantern': (0xFFD285,.37,0,'red'),
    'work': (0xFFE3B0,.49,0,'red'),
    'lit': (0xC69364,.33,.045,'green'),
    'attic': (0xB4814E,.31,.065,'blue'),
    'amber': (0x7F5E42,.35,.043,'blue'),
    'niche': (0x996331,.51,.04,'blue'),
    'middle': (0x9F672F,.52,.02,'green'),
    'sanctum': (0x825224,.42,0,'red'),
    'sheer': (0xA99476,.79,0,'lime'),
    'silk': (0xC4AB89,.67,0,'lime'),
    # Surface colours carry no exterior branding.
}


def _rgb(hexcode):
    v = [(hexcode >> i & 255)/255.0 for i in (16,8,0)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in v)+(1.,)


def _material(token):
    key = "Ripple • market / "+token
    existing = bpy.data.materials.get(key)
    if existing is not None:
        return existing
    code, roughness, metal, kind = _PALETTE[token]
    m = bpy.data.materials.new(key)
    m.diffuse_color = _rgb(code)
    if not m.use_nodes:
        m.use_nodes = True
    nodes, connect = m.node_tree.nodes, m.node_tree.links.new
    surface = nodes['Principled BSDF']
    p = surface.inputs
    p['Base Color'].default_value = _rgb(code)
    p['Metallic'].default_value = metal
    p['Roughness'].default_value = roughness
    if kind in ('lime','grain','rock'):
        tex = nodes.new('ShaderNodeTexCoord')
        vec = nodes.new('ShaderNodeVectorMath')
        vec.operation = 'MULTIPLY'
        vec.inputs[1].default_value = {
            'lime':(12.,12.,12.),'grain':(7.,43.,74.),'rock':(20.,20.,28.)
        }[kind]
        connect(tex.outputs['Object'],vec.inputs[0])
        noise = nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = 1
        noise.inputs['Detail'].default_value = 3.3
        noise.inputs['Roughness'].default_value = .62
        connect(vec.outputs[0],noise.inputs['Vector'])
        ramp = nodes.new('ShaderNodeValToRGB')
        base = _rgb(code)[:3]
        factors = (.36,1.22) if kind != 'lime' else (.66,1.09)
        for color,pos,mult in zip(ramp.color_ramp.elements,(.24,.73),factors):
            color.position = pos
            color.color = tuple(x*mult for x in base)+(1.,)
        connect(noise.outputs['Fac'],ramp.inputs[0])
        connect(ramp.outputs[0],p['Base Color'])
        relief = nodes.new('ShaderNodeBump')
        relief.inputs['Strength'].default_value = .38 if kind == 'rock' else .18
        relief.inputs['Distance'].default_value = .0037 if kind == 'rock' else .00078
        connect(noise.outputs['Fac'],relief.inputs['Height'])
        connect(relief.outputs[0],p['Normal'])
        if kind=='rock':
            # Running laterite courses projected round the four compass faces.
            uv = nodes.new('ShaderNodeSeparateXYZ')
            connect(tex.outputs['Object'],uv.inputs[0])
            proj = nodes.new('ShaderNodeMath')
            proj.operation='ADD'
            connect(uv.outputs[0],proj.inputs[0])
            connect(uv.outputs[1],proj.inputs[1])
            plane = nodes.new('ShaderNodeCombineXYZ')
            connect(proj.outputs[0],plane.inputs[0])
            connect(uv.outputs[2],plane.inputs[1])
            brick = nodes.new('ShaderNodeTexBrick')
            connect(plane.outputs[0],brick.inputs['Vector'])
            for n,v in [('Scale',1.),('Mortar Size',.0022),('Mortar Smooth',.65),
                        ('Brick Width',.110),('Row Height',.045)]:
                brick.inputs[n].default_value=v
            brick.inputs['Color1'].default_value=(.95,.92,.90,1)
            brick.inputs['Color2'].default_value=(.61,.58,.56,1)
            brick.inputs['Mortar'].default_value=(.19,.16,.13,1)
            mix = nodes.new('ShaderNodeMixRGB')
            mix.blend_type='MULTIPLY'
            mix.inputs[0].default_value=.56 if token=='sandstone' else .77
            connect(ramp.outputs[0],mix.inputs[1])
            connect(brick.outputs['Color'],mix.inputs[2])
            connect(mix.outputs[0],p['Base Color'])
            cut = nodes.new('ShaderNodeBump')
            cut.inputs['Strength'].default_value=.46
            cut.inputs['Distance'].default_value=.0022
            cut.invert=True
            connect(brick.outputs['Fac'],cut.inputs['Height'])
            connect(relief.outputs[0],cut.inputs['Normal'])
            connect(cut.outputs[0],p['Normal'])
            p['Roughness'].default_value=.97
            p['Specular IOR Level'].default_value=.063
            # A capillary stain fades from the weathered plinth. Coarse
            # mottling and finer pitting split the moisture line unevenly.
            def mathnode(op,a,b):
                node=nodes.new('ShaderNodeMath')
                node.operation=op
                for i,src in enumerate((a,b)):
                    if isinstance(src,(float,int)):
                        node.inputs[i].default_value=src
                    else:
                        connect(src,node.inputs[i])
                return node.outputs[0]
            xyz=nodes.new('ShaderNodeSeparateXYZ')
            connect(tex.outputs['Object'],xyz.inputs[0])
            moss=nodes.new('ShaderNodeTexNoise')
            connect(tex.outputs['Object'],moss.inputs[0])
            moss.inputs['Scale'].default_value=5.6
            moss.inputs['Detail'].default_value=4.2
            moss.inputs['Roughness'].default_value=.68
            wet=mathnode('MAXIMUM',0.,mathnode('SUBTRACT',.76,xyz.outputs[2]))
            edge=mathnode('ABSOLUTE',xyz.outputs[0],0.)
            strength=mathnode('ADD',mathnode('MULTIPLY',wet,.19),mathnode('MULTIPLY',edge,.23))
            filaments=mathnode('MULTIPLY',noise.outputs['Fac'],.29)
            crevices=mathnode('MULTIPLY',brick.outputs['Fac'],.125)
            value=mathnode('ADD',mathnode('ADD',strength,moss.outputs['Fac']),
                           mathnode('ADD',filaments,crevices))
            mask=nodes.new('ShaderNodeValToRGB')
            mask.color_ramp.elements[0].position=.789
            mask.color_ramp.elements[1].position=.992
            connect(value,mask.inputs[0])
            dry=nodes.new('ShaderNodeMixRGB')
            dry.inputs[2].default_value=_rgb(0x3B402A)
            connect(mask.outputs[0],dry.inputs[0])
            connect(mix.outputs[0],dry.inputs[1])
            connect(dry.outputs[0],p['Base Color'])
    elif kind == 'glass':
        # A thin pane over a real recessed interior. No painted window cards.
        p['Metallic'].default_value = .90
        p['Base Color'].default_value = _rgb(0xCDDCCF)
        edge = nodes.new('ShaderNodeFresnel')
        edge.inputs['IOR'].default_value = 1.51
        trans = nodes.new('ShaderNodeBsdfTransparent')
        trans.inputs[0].default_value = _rgb(0xEDF3ED)
        mix = nodes.new('ShaderNodeMixShader')
        connect(edge.outputs[0],mix.inputs[0])
        connect(trans.outputs[0],mix.inputs[1])
        connect(surface.outputs[0],mix.inputs[2])
        connect(mix.outputs[0],nodes['Material Output'].inputs['Surface'])
    elif kind in ('red','green','blue'):
        info = nodes.new('ShaderNodeObjectInfo')
        split = nodes.new('ShaderNodeSeparateColor')
        connect(info.outputs['Color'],split.inputs[0])
        gain = nodes.new('ShaderNodeMath')
        gain.operation = 'MULTIPLY'
        gain.inputs[1].default_value = 3.
        connect(split.outputs[{'red':0,'green':1,'blue':2}[kind]],gain.inputs[0])
        connect(gain.outputs[0],p['Emission Strength'])
        p['Emission Color'].default_value = _rgb(code)
        p['Base Color'].default_value = _rgb(0x251A14 if token != 'lantern' else 0x9A7241)
        m.cycles.emission_sampling = 'FRONT' if token == 'work' else 'NONE'
        if token in ('attic','amber','lit','sanctum','middle','niche'):
            # Falloff behind the glazing, never a uniformly emissive rectangle.
            noise = nodes.new('ShaderNodeTexNoise')
            coord = nodes.new('ShaderNodeTexCoord')
            connect(coord.outputs['Object'],noise.inputs['Vector'])
            noise.inputs['Scale'].default_value=4.72
            noise.inputs['Detail'].default_value=1.2
            r = nodes.new('ShaderNodeValToRGB')
            r.color_ramp.elements[0].position=.33
            r.color_ramp.elements[0].color=_rgb(0x2B170D)
            r.color_ramp.elements[1].position=.71
            r.color_ramp.elements[1].color=_rgb(code)
            connect(noise.outputs['Fac'],r.inputs[0])
            connect(r.outputs[0],p['Emission Color'])
    return m


def _ease(t, start, end):
    s = min(1.,max(0.,(t-start)/(end-start)))
    return s*s*(3-2*s)


def _point(p, side):
    x,y,z = p
    return ((x,y,z),(-y,x,z),(-x,-y,z),(y,-x,z))[side%4]


class _Batch:
    """Single mesh per hinge or architectural mass, with indexed materials."""
    def __init__(self, owner, name, pivot=(0.,0.,0.), parent=None):
        self.owner = owner
        self.pivot = Vector(pivot)
        self.side = 0
        self.verts, self.faces, self.indices, self.smooth = [], [], [], []
        self.palette = {}
        self.mesh = bpy.data.meshes.new(name)
        self.obj = bpy.data.objects.new(owner.label+' / '+name,self.mesh)
        bpy.context.collection.objects.link(self.obj)
        self.obj.parent = owner.root if parent is None else parent.obj
        self.obj.location = self.pivot if parent is None else self.pivot-parent.pivot
        owner.batches.append(self)

    def add(self,verts,faces,mat,smooth=False):
        offset = len(self.verts)
        if self.side:
            self.verts.extend([_point(p,self.side) for p in verts])
        else:
            self.verts.extend(verts)
        self.faces.extend([tuple(offset+i for i in f) for f in faces])
        self.indices.extend([self.palette.setdefault(mat,len(self.palette))]*len(faces))
        self.smooth.extend([smooth]*len(faces))

    def finish(self):
        x,y,z = self.pivot
        verts = [(a-x,b-y,c-z) for a,b,c in self.verts]
        self.mesh.from_pydata(verts,[],self.faces)
        for mat in self.palette:
            self.mesh.materials.append(_material(mat))
        self.mesh.polygons.foreach_set('material_index',self.indices)
        self.mesh.polygons.foreach_set('use_smooth',self.smooth)
        self.mesh.update()
        self.owner.triangles += sum(len(face)-2 for face in self.faces)
        if any(_PALETTE[m][3] in ('red','green','blue') for m in self.palette):
            self.owner.lit.append(self.obj)
        self.faces = self.verts = self.indices = self.smooth = None

    def box(self, x,y,z, w,d,h, mat):
        a,b,c = w*.5,d*.5,h*.5
        v = [(x+i,y+j,z+k) for k in (-c,c)
             for i,j in ((-a,-b),(a,-b),(a,b),(-a,b))]
        self.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),
                    (2,3,7,6),(3,0,4,7)],mat)

    def sheet(self,v,mat):
        self.add(v,[tuple(range(len(v)))],mat)

    def prism(self, points, y, d, mat):
        """Extrude a CCW XZ contour away from the lens."""
        n = len(points)
        verts = [(x,y+i,z) for i in (0,d) for x,z in points]
        faces = [tuple(range(n)),tuple(reversed(range(n,2*n)))]
        for i in range(n):
            k = (i+1)%n
            faces.append((i,n+i,n+k,k))
        self.add(verts,faces,mat)

    def stack(self, rings, mat):
        n = len(rings[0])
        v = [p for ring in rings for p in ring]
        f = [tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))]
        f.extend((i+j,i+(j+1)%n,i+n+(j+1)%n,i+n+j)
                 for i in range(0,len(v)-n,n) for j in range(n))
        self.add(v,f,mat)

    def molding(self,x,y,z,w,d,h,mat,bevel=.006):
        def ring(a,b,k):
            r = min(bevel,.4*a,.4*b)
            return [(x+i,y+j,k) for i,j in ((-a+r,-b),(a-r,-b),(a,-b+r),(a,b-r),
                                            (a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r))]
        m = min(bevel,h*.35)
        self.stack([ring(w*.5-m,d*.5-m,z),ring(w*.5,d*.5,z+m),
                    ring(w*.5,d*.5,z+h-m),ring(w*.5-m,d*.5-m,z+h)],mat)

    def lathe(self,x,y,profile,mat,n=10,smooth=True):
        rays = [(cos(i*tau/n),sin(i*tau/n)) for i in range(n)]
        v = [(x+r*dx,y+r*dy,z) for z,r in profile for dx,dy in rays]
        f = [(j+i,j+(i+1)%n,j+n+(i+1)%n,j+n+i)
             for j in range(0,len(v)-n,n) for i in range(n)]
        self.add(v,f,mat,smooth)
        self.sheet(list(reversed(v[:n])),mat)
        self.sheet(v[-n:],mat)

    def pipe(self,a,b,r,mat,n=6,r2=None):
        o = Vector(a)
        p = Vector(b)
        w = (p-o).normalized()
        i = Vector((1,0,0)) if abs(w.x)<.94 else Vector((0,0,1))
        j = w.cross(i).normalized()
        i = j.cross(w)
        rays = [(i*cos(tau*k/n)+j*sin(tau*k/n)) for k in range(n)]
        v = [o+r*t for t in rays]+[p+(r if r2 is None else r2)*t for t in rays]
        faces = [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        faces.extend([tuple(reversed(range(n))),tuple(range(n,2*n))])
        self.add(v,faces,mat)

    def beam(self,a,b,w,d,mat):
        """Rectangular rafter or diagonal ornamental brace."""
        m,u = Vector(a),Vector(b)
        z = (u-m).normalized()
        axis = Vector((0,0,1)) if abs(z.z)<.98 else Vector((0,1,0))
        x = axis.cross(z).normalized()
        y = z.cross(x).normalized()
        corners = [x*w*.5*i+y*d*.5*j for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        self.stack([[p+v for v in corners] for p in (m,u)],mat)

    def pane(self, x,y,z,w,h,mat):
        self.sheet([(x-w*.5,y,z),(x+w*.5,y,z),(x+w*.5,y,z+h),(x-w*.5,y,z+h)],mat)

    def surround(self,x,y,z,w,h,thick,depth,mat):
        for sign in (-1,1):
            self.box(x+sign*(w-thick)*.5,y,z+h*.5,thick,depth,h,mat)
        for t in [z+.5*thick,z+h-.5*thick]:
            self.box(x,y,t,w-2*thick,depth,thick,mat)

    def arc(self,x,y,z,r,rise,width,depth,mat,n=14):
        # Genuine arched intrados. Separate top and bottom strips keep
        # bevels crisp even when the arch is smaller than 30 output pixels.
        pts = []
        for i in range(n+1):
            a = pi*i/n
            pts.append([(x+q*cos(a),yy,z+h*sin(a))
                        for q,h,yy in [(r,rise,y),(r+width,rise+width,y),
                                       (r+width,rise+width,y+depth),(r,rise,y+depth)]])
        self.stack(pts,mat)


class Miniature:
    def __init__(self,kind,seed):
        self.kind, self.seed, self.rng = kind,int(seed),Random(int(seed))
        self.label = 'Ripple / %s %s'%(kind, seed)
        self.root = bpy.data.objects.new(self.label,None)
        self.root.empty_display_type = 'PLAIN_AXES'
        self.root.empty_display_size = .092
        bpy.context.collection.objects.link(self.root)
        self.batches, self.lit, self.hinges = [],[],[]
        self.triangles = 0
        self.brightness = 1.
        self.mass = _Batch(self,'masonry')
        self.detail = _Batch(self,'joinery')
        self.window = _Batch(self,'interior')
        self.accent = self.rng.choice(('pine','juniper','lake','pine'))
        self.plaster = self.rng.choice(('bone','chalk','patina','bone'))
        self.tint = .87+.13*self.rng.random()

    def hinge(self,name,pivot,axis,closed,opened,begin,end,parent=None):
        piece = _Batch(self,name,pivot,parent)
        self.hinges.append((piece.obj,axis,radians(closed),radians(opened),begin,end))
        return piece

    def wake(self,t):
        """Set the whole building's state without touching its placement.
        Controls are absolute, deterministic, reversible and subframe-safe.
        """
        t = min(1.,max(0.,float(t)))
        power = max(0.,self.brightness)
        channels = (.975*_ease(t,.03,.36),.62*_ease(t,.08,.62),self.tint*.47*_ease(t,.24,.96))
        if self.kind == 'prang':
            channels = (.75*_ease(t,.08,.46),.52*_ease(t,.22,.68),.62*_ease(t,.42,.98))
        c = tuple(min(1.,x*power) for x in channels)+(1.,)
        for obj in self.lit:
            obj.color = c
        for obj,axis,start,finish,begin,end in self.hinges:
            obj.rotation_euler[axis] = start+(finish-start)*_ease(t,begin,end)
        if hasattr(self,'valance'):
            fabric,frames = self.valance
            fabric.rotation_euler.x = -sum(ob.rotation_euler.x for ob in frames)
        return self

    def finalize(self):
        for b in self.batches:
            b.finish()
        self.root['triangle_count'] = self.triangles
        self.root['seed'] = self.seed
        self.root['market_type'] = self.kind
        return self.wake(0)



def _roof(m,z0,z1,hx,hy,rx,ry,finish,rows=7,course=.061,flare=.009):
    """Four hipped faces. Individual overlapping clay or glazed cover tiles."""
    rng = m.rng
    b = _Batch(m,'roof • courses')
    for side in range(4):
        b.side = side
        w,d,a,c = (hx,hy,rx,ry) if side%2==0 else (hy,hx,ry,rx)
        def point(u,t,delta=0):
            edge = w+(a-w)*t
            return (u*edge,-d+t*(d-c),z0+(z1-z0)*t+delta+flare*abs(u)**4*(1-t))
        b.sheet([point(-1,0,-.013),point(1,0,-.013),point(1,1,-.005),point(-1,1,-.005)],
                'umber' if finish=='tile' else 'pine')
        b.beam((-w,-d,z0-.012),(w,-d,z0-.012),.024,.032,'walnut')
        b.beam((-w,-d-.002,z0-.003),(w,-d-.002,z0-.003),.024,.004,'brass')
        nrows = max(2,round(rows*(d-c)/max(.0001,hy-ry)))
        for row in range(nrows):
            t0,t1 = row/nrows,(row+1)/nrows
            count = max(2,round(2*(w+(a-w)*t0)/course))
            for j in range(count):
                u0,u1 = 2*j/count-1,2*(j+1)/count-1
                mat = finish+str(rng.choices((0,1,2,3),(5,3,2,1))[0])
                profile = [(u0,0),(u0+.27*(u1-u0),.0055),(u1,0)]
                v = [point(u,t0,.0068+offset) for u,offset in profile]
                v.extend([point(u,t1,.0015+offset*.76) for u,offset in profile])
                v.extend([point(u0,t0,.0008),point(u1,t0,.0008)])
                b.add(v,[(0,1,4,3),(1,2,5,4),(6,7,2,1,0)],mat)
        for j in range(7):
            x = (j/6-.5)*1.83*w
            b.box(x,-d+.039,z0-.033,.016,.072,.045,'teak')
        b.pipe(point(1,0,.010),point(1,1,.008),.013,finish+'1',7)
    b.side = 0
    if ry < .003:
        b.pipe((-rx-.01,0,z1+.012),(rx+.01,0,z1+.012),.018,finish+'1',10)
        for s in (-1,1):
            b.pipe((s*(rx-.004),0,z1+.012),(s*(rx+.024),0,z1+.031),.018,finish+'0',9,.012)
            b.pipe((s*(rx+.019),0,z1+.031),(s*(rx+.023),0,z1+.052),.011,'brass',7,.004)
    else:
        b.box(0,0,z1-.012,2*rx,2*ry,.024,'walnut')
    return b


def _entry_steps(b,w=.74):
    b.molding(0,0,0,.965,.716,.043,'basalt',.007)
    b.molding(0,0,.041,.944,.704,.030,'sand',.004)
    b.molding(0,-.359,.004,w,.090,.024,'basalt',.005)
    b.molding(0,-.346,.025,w-.028,.071,.026,'sand',.005)
    b.box(0,-.352,.054,w-.07,.032,.009,'bronze')


def _lantern(b,x,y,z,r=.028):
    b.pipe((x,y,z),(x,y,z-.042),.0036,'bronze',6)
    b.lathe(x,y,[(z-.119,r*.22),(z-.111,r*.78),(z-.054,r*.83),
                 (z-.047,r*.45)],'lantern',8,False)
    b.lathe(x,y,[(z-.056,r*1.08),(z-.051,r*1.12),(z-.041,r*.33),
                 (z-.033,r*.23)],'bronze',8,False)
    b.lathe(x,y,[(z-.125,r*.26),(z-.114,r*.87),(z-.109,r*.92)],'brass',8,False)
    for j in range(4):
        a = j*pi*.5 + pi*.25
        xx,yy = x+cos(a)*r*.86,y+sin(a)*r*.86
        b.box(xx,yy,z-.083,.0035,.0035,.06,'bronze')



def _inner_shop(m,x,y,w,h):
    """View into a lit storeroom beyond the street, with daylight falloff."""
    b = m.window
    b.box(x,y+.30,.070+h*.5,w,.036,h,'ebony')
    b.pane(x,y+.278,.07,w,h,'lit')
    b.box(x,y+.138,.074,w,.341,.009,'teak')
    for s in (-1,1):
        b.box(x+s*(.5*w-.006),y+.148,.07+h*.5,.012,.329,h,'walnut')
    for i,z in enumerate((.145,.249,.353)):
        b.box(x,y+.180,z,w,.153,.009,'teak')
        b.box(x,y+.106,z,.92*w,.006,.004,'bronze')
        for j in range(6):
            xx = x+(j-2.5)*(w-.037)/6
            hh = m.rng.uniform(.029,.075)
            b.box(xx,y+.148,z+.005+hh*.5,.026,.034,hh,
                  m.rng.choice(('night','bronze','copper','porcelain','teak')))
    _lantern(b,x,y+.013,.070+h,.021)
    b.sheet([(x-.50*w,y,.068+h),(x-.50*w,y+.142,.068+h),
             (x+.50*w,y+.142,.068+h),(x+.50*w,y,.068+h)],'work')


def _drapes(b,x,y,z,w,h):
    # Folded cloth returns into the recess. Thin front panes catch reflections.
    for sign in (-1,1):
        edge = x+.44*w*sign
        for j in range(3):
            a,c = j/3,(j+1)/3
            def p(i,t,factor):
                return (edge-sign*i*factor*w,y-.004*(i==1./3),z+t*h)
            b.sheet([p(a,.07,.111),p(c,.07,.111),p(c,.57,.069),p(a,.57,.069)],
                    'silk' if j==1 else 'sheer')
            b.sheet([p(a,.57,.069),p(c,.57,.069),p(c,.933,.241),p(a,.933,.241)],
                    'silk' if j==1 else 'sheer')
    b.pane(x,y-.008,z+.018,w-.026,h-.036,'glass')


def _lightside(b,x,y,base,w,h,timber='walnut',panel='attic'):
    b.box(x,y+.005,base+h*.5,w+.032,.021,h+.032,'shadow')
    b.pane(x,y-.007,base,w,h,panel)
    if panel in ('lit','attic','amber'):
        _drapes(b,x,y-.009,base,w,h)
    b.surround(x,y-.015,base,w,h,.016,.034,timber)
    b.box(x,y-.024,base+h*.54,.009,.021,h*.90,timber)
    for position in [.37,.75]:
        b.box(x,y-.024,base+h*position,w-.022,.019,.008,timber)
    b.box(x,y-.015,base-.010,w+.049,.053,.018,'bone')


def _swing(m,x,y,base,w,h,index,colour,mode='louvre',top='attic',angle=103):
    """Paired leaves have their own hinge lines. Interior stays recessed."""
    d = m.detail
    if mode=='louvre':
        if (m.seed+index)%3==0:
            top='amber'
        _lightside(d,x,y+.037,base,w,h,colour,top)
    else:
        if top:
            d.pane(x,y+.020,base,w,h,top)
        d.surround(x,y+.010,base,w+.016,h+.014,.016,.045,'ebony')
    for sign in (-1,1):
        p = x+sign*(w*.5-.003)
        start = .09+index*.074+(.05 if sign>0 else 0.)
        finish = min(1.,start+.57+(index%2)*.06)
        stop = angle-(2.25*((m.seed+index*3+sign)%5) if mode=='louvre' else 0.)
        b = m.hinge(mode+' • %02d %s'%(index,'R' if sign==1 else 'L'),
                    (p,y,base),2,0,sign*stop,start,finish)
        width = .5*w-.004
        cx = p-sign*width*.5
        d.pipe((p,y,base-.004),(p,y,base+h+.008),.0048,'brass',6)
        b.surround(cx,y,base,width,h,.011,.013,colour)
        b.box(cx,y,base+.044,width-.012,.010,.068,colour)
        b.box(cx,y-.007,base+.040,width-.024,.005,.042,'walnut' if mode=='door' else colour)
        if mode=='louvre':
            for j in range(12):
                a = base+.076+j*(h-.087)/12.
                b.sheet([(cx-width*.5+.009,y-.010,a),(cx+width*.5-.009,y-.010,a),
                         (cx+width*.5-.009,y+.002,a+.016),(cx-width*.5-.009,y+.002,a+.016)],
                        colour)
        elif mode=='door':
            b.box(cx,y,base+h*.5,width-.011,.013,h-.015,'walnut')
            for j in range(4):
                zz = base+.074+(h-.108)*j/4
                b.surround(cx,y-.011,zz,width-.032,(h-.135)/4,.006,.008,'bronze')
            b.box(cx-sign*width*.28,y-.016,base+h*.49,.010,.012,.033,'brass')
        else:
            b.pane(cx,y,base+.067,width-.021,h-.080,'glass')
            b.box(cx,y,base+h*.72,width,.018,.009,colour)
            b.box(cx-sign*width*.33,y-.013,base+h*.52,.006,.013,.044,'brass')
        b.box(cx,y-.004,base+.078,width,.016,.009,colour)
        for pos in (.21,.87):
            b.box(p-sign*.009,y-.009,base+h*pos,.020,.006,.009,'bronze')


def _balcony(m,x,y,z,w,mat,posts=12):
    d = m.detail
    d.box(x,y+.042,z,w,.103,.033,'walnut')
    d.box(x,y-.012,z+.006,w+.009,.015,.023,'brass')
    d.box(x,y-.009,z+.139,w+.014,.032,.017,mat)
    d.box(x,y-.009,z+.150,w+.016,.034,.005,'bronze')
    d.box(x,y-.008,z+.035,w+.009,.020,.011,mat)
    for j in range(posts+1):
        xx = x+w*(j/posts-.5)
        if j%4==0:
            d.box(xx,y-.008,z+.083,.026,.026,.143,mat)
            d.box(xx,y-.008,z+.157,.032,.032,.011,'brass')
        else:
            d.lathe(xx,y-.008,[(z+.040,.008),(z+.064,.006),(z+.082,.011),
                        (z+.092,.010),(z+.103,.006),(z+.136,.008)],mat,6,False)
    for xx in (x-w*.5,x+w*.5):
        d.box(xx,y+.054,z+.140,.022,.133,.017,mat)
        d.beam((xx,y+.010,z-.008),(xx,y+.103,z-.111),.025,.023,'teak')
        d.pipe((xx,y+.053,z+.041),(xx,y+.053,z+.139),.008,mat)


def _column(b,x,y,z,height,finish):
    for dz,w,h,mt in [
        (0,.081,.044,'basalt'),(.044,.078,.023,'sand'),(.067,.068,.014,finish),
        (.080,.055,height-.155,finish),(height-.088,.061,.012,'bronze'),
        (height-.074,.064,.028,finish),(height-.046,.076,.020,finish),
        (height-.026,.089,.026,'bone')
    ]:
        b.box(x,y,z+dz+h*.5,w,w,h,mt)
    b.box(x,y-.027,z+height*.505,.014,.004,height*.54,'sand')


def _cornice(b,z,w,d,mat):
    for offset,extra,h,material in [
        (0,0,.022,mat),(.022,.016,.014,mat),(.036,.008,.007,'bronze'),
        (.043,.029,.018,mat),(.061,.05,.013,mat)
    ]:
        b.box(0,0,z+offset+h*.5,w+extra,d+extra,h,material)



def _coffee_station(m):
    b = m.window
    # A complete little counter seen through the storefront.
    b.sheet([(-.40,-.329,.562),(-.40,-.059,.562),
             (.148,-.059,.562),(.148,-.329,.562)],'work')
    b.box(-.15,-.130,.137,.466,.139,.158,'walnut')
    for i in range(21):
        b.box(-.364+i*.021,-.202,.141,.014,.011,.120,'teak')
    b.molding(-.15,-.130,.208,.506,.170,.024,'chalk',.004)
    b.molding(-.144,-.108,.237,.265,.108,.024,'chrome',.006)
    b.box(-.144,-.065,.308,.251,.048,.129,'copper')
    b.box(-.144,-.095,.301,.213,.010,.101,'chrome')
    b.molding(-.144,-.103,.345,.264,.124,.052,'copper',.009)
    b.box(-.144,-.166,.37,.240,.007,.032,'iron')
    b.box(-.144,-.166,.349,.223,.008,.005,'lantern')
    for x in (-.182,-.155,-.128,-.101):
        b.pipe((x,-.174,.371),(x,-.178,.371),.005,'porcelain',6)
    for x in (-.221,-.172,-.123,-.074):
        b.lathe(x,-.152,[(.260,.010),(.264,.016),(.286,.017)],'porcelain',8)
    for j in (0,1):
        b.box(-.25+j*.208,-.163,.142,.011,.047,.125,'brass')
    for side in (-1,1):
        xp = -.144+side*.06
        b.pipe((xp,-.163,.369),(xp,-.180,.369),.012,'brass',9)
        b.lathe(xp,-.137,[(.313,.020),(.318,.028),(.335,.028),(.341,.022),(.347,.022)],'chrome',10)
        b.pipe((xp,-.14,.32),(xp+.044,-.19,.313),.006,'ebony')
        b.box(-.144+side*.121,-.103,.30,.014,.039,.103,'brass')
    b.pipe((-.014,-.137,.349),(.007,-.160,.276),.004,'chrome')
    for i in range(6):
        x = -.244+i*.040
        b.lathe(x,-.101,[(.395,.016),(.403,.017),(.421,.011)],'porcelain',7)
    b.lathe(-.336,-.102,[(.23,.033),(.256,.033),(.264,.021),(.329,.023),
                         (.333,.030),(.342,.031)],'iron',10)
    b.lathe(-.336,-.102,[(.342,.013),(.362,.014),(.403,.034),(.422,.034)],'teak',10)
    b.pipe((-.336,-.102,.422),(-.336,-.102,.429),.035,'bronze',8)
    # Back shelves with uneven rows of vessels. The glass is on the façade.
    for k,z in enumerate([.225,.360,.471]):
        b.box(-.095,.245,z,.682,.089,.013,'walnut')
        for j in range(11):
            x = -.377+j*.056
            r = m.rng.uniform(.013,.023)
            h = m.rng.uniform(.044,.086)
            b.pipe((x,.234,z+.006),(x,.234,z+h),r,m.rng.choice(('teak','bronze','walnut','pine')))
            b.pipe((x,.234,z+h),(x,.234,z+h+.008),r+.001,'brass')
    for x in (-.307,-.086,.141):
        _lantern(b,x,-.178,.585,.035)


def _awning(m):
    # Three linked leaf frames. Cloth is mounted between the hinge axes.
    y, top, length = -.370,.616,.075
    previous = None
    leaves = []
    for k,(start,finish) in enumerate([(0,-76),(-10,-9),(9,6)]):
        z = top-k*length
        b = m.hinge('canopy • fold %d'%k,(0,y,z),0,start,finish,
                    .06+.105*k,.69+.115*k,previous)
        for s in [-1,1]:
            b.box(s*.432,y,z-.5*length,.011,.013,length,'bronze')
        b.pipe((-.446,y,z),(.446,y,z),.0064,'brass',7)
        for i in range(11):
            x = (i-5)*.078
            b.box(x,y,z-.5*length,.078,.006,length,'stripe')
            b.box(x-.033,y-.0039,z-.5*length,.008,.0015,length,'canvas')
            b.box(x-.025,y-.0037,z-.5*length,.0025,.0016,length,'canvas')
        previous = b
        leaves.append(b.obj)
    z = top-3*length
    frill = _Batch(m,'canopy • suspended scallops',(0,y,z),previous)
    m.valance = frill.obj,leaves
    frill.pipe((-.441,y,z),(.441,y,z),.007,'bronze',8)
    for i in range(11):
        x = (i-5)*.078
        edge = [(x+.039*cos(j*pi/8),z-.019-.019*sin(j*pi/8)) for j in range(8,-1,-1)]
        frill.prism(edge+[(x+.039,z),(x-.039,z)],y-.004,.006,'stripe')
        for a,c in zip(edge[:-1],edge[1:]):
            frill.sheet([(a[0],y-.0045,a[1]),(c[0],y-.0045,c[1]),
                         (c[0],y-.0045,c[1]+.0045),(a[0],y-.0045,a[1]+.0045)],'canvas')


def _cafe(m):
    b,d,g = m.mass,m.detail,m.window
    color = 'pine' if m.seed%2 else 'juniper'
    _entry_steps(b,.833)
    # Pale lime walls, blackened plinth, clerestory above the long glazing.
    b.box(0,.321,.453,.918,.046,.776,m.plaster)
    g.pane(0,.296,.074,.862,.515,'lit')
    for side in [-1,1]:
        b.box(side*.439,.021,.451,.044,.60,.756,m.plaster)
        _column(b,side*.433,-.312,.067,.548,color)
        d.side = 1 if side==1 else 3
        for i in (-.136,.130):
            _lightside(d,i,-.462,.181,.190,.310,'walnut','lit')
        d.side = 0
    b.box(0,0,.589,.938,.684,.050,'walnut')
    b.box(0,-.343,.591,.957,.037,.018,'brass')
    b.box(0,-.318,.097,.815,.040,.052,color)
    for i,x in enumerate([-.403,-.272,-.015,.116,.401]):
        d.box(x,-.305,.344,.019,.043,.461,color)
        d.box(x-.006,-.328,.344,.0029,.006,.447,'brass')
    g.pane(-.145,-.303,.112,.523,.437,'glass')
    d.box(-.145,-.314,.504,.527,.024,.013,color)
    for x in [-.335,-.142,.051]:
        d.box(x,-.315,.537,.007,.012,.060,'brass')
    _coffee_station(m)
    _swing(m,.260,-.343,.071,.254,.456,1,color,'pane',None,73)
    b.box(.257,-.314,.544,.270,.037,.023,color)
    g.pane(.257,-.307,.531,.255,.052,'lit')
    b.box(0,.020,.715,.900,.590,.225,'sand')
    for i,x in enumerate([-.312,-.105,.105,.312]):
        _lightside(d,x,-.280,.648,.171,.148,color,'amber' if (m.seed+i)%3==0 else 'attic')
        # Bronze transom lattice, offset from the wall for genuine shadow.
        for sign in (-1,1):
            d.beam((x-.068,-.313,.724+sign*.054),(x+.068,-.313,.724-sign*.054),
                   .006,.006,'bronze')
        d.box(x,-.312,.727,.006,.010,.121,'bronze')
    for x in (-.432,.432):
        b.molding(x,-.286,.609,.055,.110,.209,color,.005)
    _cornice(b,.791,.911,.644,color)
    _roof(m,.868,.994,.490,.385,.277,0,'jade',6,.049)
    _awning(m)


def _house(m):
    b,d = m.mass,m.detail
    timber = m.rng.choice(('walnut','pine','teak'))
    _entry_steps(b)
    for sign in (-1,1):
        b.box(sign*.289,.038,.29,.324,.514,.46,m.plaster)
    _inner_shop(m,.0,-.225,.247,.418)
    b.box(0,.002,.824,.916,.585,.506,m.plaster)
    _cornice(b,.497,.928,.664,m.plaster)
    for x in (-.444,-.146,.146,.444):
        _column(b,x,-.302,.061,.437,'bone')
        b.box(x,-.303,.806,.049,.045,.486,timber)
        b.box(x,-.309,1.026,.067,.066,.065,'teak')
    for i,x in enumerate((-.295,0,.295)):
        if i == 1:
            _swing(m,0,-.276,.07,.238,.366,0,timber,'pane',None,72)
        else:
            _lightside(d,x,-.229,.071,.231,.357,timber,'lit')
            for j in range(5):
                u = x-.095+j*.048
                d.box(u,-.253,.157,.043,.027,.151,'walnut')
                d.box(u,-.270,.154,.032,.007,.127,'teak')
                d.box(u,-.253,.334,.007,.019,.181,'teak')
        d.box(x,-.256,.459,.256,.036,.034,timber)
        for j in range(7):
            d.box(x-.100+j*.033,-.278,.458,.018,.007,.014,'shadow')
        _swing(m,x,-.342,.744,.212,.266,i,m.accent,'louvre','attic',101)
        d.surround(x,-.303,.717,.243,.316,.014,.019,'teak')
        d.box(x,-.308,.647,.231,.018,.090,timber)
        d.surround(x,-.320,.611,.217,.073,.007,.010,'bronze')
    for x in (-.299,.299):
        _lantern(m.window,x,-.362,.51,.024)
    _balcony(m,0,-.412,.563,.901,timber,16)
    for side in (1,3):
        d.side = side
        for x in (-.134,.130):
            _lightside(d,x,-.458,.741,.174,.239,timber,'attic')
        _lightside(d,.017,-.453,.191,.198,.226,timber,'night')
        for i in range(9):
            z = .595+i*.049
            d.box(0,-.460,z,.571,.008,.005,'sand')
    d.side = 0
    b.box(0,0,1.064,.947,.672,.043,'walnut')
    ztop = 1.275+.022*(m.seed%4)
    _roof(m,1.108,ztop,.49,.416,.250+.027*(m.seed%4),0,'tile',9,.048)
    # A vented timber gable breaks the ridgeline of the clay roof.
    h = 1.248+(m.seed%3)*.015
    d.prism([(-.152,1.103),(.152,1.103),(0,h)],-.394,.271,'walnut')
    for j in range(6):
        d.box(0,-.397,1.123+.017*j,.193-.027*j,.018,.010,'teak')
    for s in (-1,1):
        d.beam((0,-.407,h+.014),(s*.169,-.407,1.101),.038,.022,'teak')
        d.beam((0,-.428,h+.009),(s*.164,-.428,1.103),.007,.006,'bronze')
        d.sheet([(0,-.410,h+.024),(s*.172,-.410,1.11),
                 (s*.172,-.126,1.11),(0,-.126,h+.024)],'tile2')
        for j in range(6):
            y = -.397+.045*j
            d.pipe((0,y,h+.025),(s*.166,y,1.113),.008,'tile1',5)
    d.pipe((0,-.422,h+.025),(0,-.126,h+.025),.013,'tile0',7)



def _arch_opening(b,x,y,z,r,rise,head,depth,stone):
    # An open barrel, not a dark shape applied to a solid façade.
    contour = [(x+r*cos(pi*j/16),z+rise*sin(pi*j/16)) for j in range(16,-1,-1)]
    b.prism(contour+[(x+r,head),(x-r,head)],y,depth,stone)
    b.arc(x,y-.011,z,r,rise,.018,.018,'chalk',16)
    b.arc(x,y-.017,z,r+.015,rise+.015,.006,.013,'sand',16)
    b.prism([(x-.012,z+rise-.008),(x+.012,z+rise-.008),
             (x+.020,z+rise+.032),(x-.020,z+rise+.032)],y-.028,.030,'bone')


def _fanlight(b,x,y,z,r,h):
    contour = [(x+r*cos(pi*j/16),z+h*sin(pi*j/16)) for j in range(17)]
    b.sheet([(xx,y,zz) for xx,zz in contour],'attic')
    b.arc(x,y-.021,z,r,h,.015,.028,'bone')
    b.arc(x,y-.027,z,r+.015,h+.015,.006,.016,'sand')
    b.box(x,y-.015,z,2*r+.030,.031,.014,'walnut')
    for j in range(1,6):
        a = pi*j/6
        b.pipe((x,y-.012,z),(x+r*cos(a),y-.012,z+h*sin(a)),.0038,'bronze',5)


def _arcade(m):
    b,d = m.mass,m.detail
    stucco = 'bone' if m.seed%3 else 'patina'
    accent = 'juniper' if m.seed%2 else 'pine'
    _entry_steps(b,.851)
    # A set-back shopfront makes a shaded passage beneath the upper floor.
    for sign in (-1,1):
        b.box(sign*.234,.029,.295,.232,.447,.469,'walnut')
    _inner_shop(m,.0,-.204,.236,.445)
    for x in (-.230,.230):
        _lightside(d,x,-.205,.085,.199,.358,'walnut','lit')
        for u in (-.088,.088):
            d.box(x+u,-.234,.182,.018,.019,.180,'ebony')
        d.surround(x,-.230,.087,.184,.120,.014,.018,'teak')
    for x in (-.432,-.144,.144,.432):
        _column(b,x,-.314,.060,.304,stucco)
        b.box(x,-.312,.438,.056,.064,.154,stucco)
    for x in (-.288,0,.288):
        _arch_opening(b,x,-.344,.363,.117,.118,.527,.056,stucco)
        _lantern(m.window,x,-.267,.503,.023)
    for side in (1,3):
        d.side = side
        for x in (.0,.314):
            _column(d,x,-.432,.060,.304,stucco)
            d.box(x,-.432,.438,.069,.061,.171,stucco)
        for x in (-.157,.157):
            _arch_opening(d,x,-.462,.363,.126,.115,.527,.058,stucco)
            _lightside(d,x,-.354,.096,.177,.336,'walnut','lit')
    d.side = 0
    _cornice(b,.518,.934,.682,'bone')
    b.box(0,.0,.840,.887,.595,.507,stucco)
    for x in (-.426,-.143,.143,.426):
        b.box(x,-.305,.834,.043,.040,.494,'bone')
        b.box(x,-.311,.640,.060,.048,.096,'sand')
        b.box(x,-.314,1.056,.063,.048,.057,'bone')
        b.box(x,-.331,1.027,.056,.024,.009,'bronze')
    for i,x in enumerate((-.285,0,.285)):
        _swing(m,x,-.349,.696,.177,.226,i,accent,'louvre','attic',101)
        _fanlight(d,x,-.309,.935,.096,.103)
        d.box(x,-.324,.682,.226,.069,.025,'chalk')
        d.surround(x,-.305,.598,.215,.061,.008,.012,'sand')
    _balcony(m,0,-.387,.598,.272,accent,8)
    for side in (1,3):
        d.side = side
        for x in (-.134,.134):
            _lightside(d,x,-.450,.705,.164,.208,accent)
            _fanlight(d,x,-.458,.924,.088,.096)
        d.box(0,-.447,.664,.591,.029,.019,'bone')
    d.side = 0
    _cornice(b,1.059,.907,.645,'chalk')
    # Double hipped skirt over the corner gallery.
    _roof(m,1.152,1.236,.489,.413,.392,.295,'jade',3,.050,.016)
    b.box(0,0,1.251,.775,.577,.071,'walnut')
    for x in (-.281,-.092,.092,.281):
        b.pane(x,-.292,1.244,.153,.026,'attic')
    _roof(m,1.299,1.477,.426,.336,.178,0,'jade',6,.050,.010)
    # A central pierced pediment with restrained concentric raised profiles.
    d.prism([(-.164,1.119),(.164,1.119),(.131,1.178),(.102,1.194),
             (.081,1.233),(0,1.261),(-.081,1.233),(-.102,1.194),(-.131,1.178)],
            -.419,.094,stucco)
    d.arc(0,-.428,1.145,.112,.109,.015,.022,'chalk')
    d.arc(0,-.436,1.145,.099,.095,.006,.014,'bronze')
    _fanlight(d,0,-.423,1.146,.074,.069)
    for x in (-.141,.141):
        d.lathe(x,-.394,[(1.118,.021),(1.165,.020),(1.180,.011),(1.195,.003)],'sand',8,False)



def _prang_course(b,profile,stone):
    """Re-entrant plan with keyed corners, erosion and small chips."""
    plan = [(-.76,-.86),(-.46,-.86),(-.46,-.95),(-.34,-.95),
            (-.34,-1),(.34,-1),(.34,-.95),(.46,-.95),(.46,-.86),(.76,-.86)]
    q = b.owner.rng
    rings=[]
    for z,w in profile:
        ring=[]
        for k in range(4):
            for x,y in plan:
                loss= q.uniform(.024,.076) if q.random()<.115 else q.uniform(.0,.017)
                ring.append(_point((x*w,y*w*(1-loss),z+q.uniform(-.003,.003)),k))
        rings.append(ring)
    b.stack(rings,stone)


def _eroded_block(b,x,y,z,w,d,h,stone):
    # Trapezoidal blocks with chipped outer corners instead of perfect cuboids.
    q=b.owner.rng
    x0,x1=x-.5*w,x+.5*w
    z0,z1=z-.5*h,z+.5*h
    c=q.uniform(.08,.34)*min(w,h)
    contour=[(x0+c,z0),(x1-c*.8,z0+.001),(x1,z0+c),
             (x1,z1-c*.6),(x1-.5*c,z1),(x0+c,z1-.002),(x0,z1-c),(x0,z0+c)]
    b.prism(contour,y,d,stone)


def _ogive(b,x,y,z,w,h,k,depth,mt):
    """Stepped, pointed sandstone niche hood."""
    center = [(0,1),(.30,.791),(.605,.599),(.790,.438),(.915,.20),(1,0)]
    profile = [(-a,c) for a,c in reversed(center[1:])]+center
    b.stack([[(x+u*a,y+offset,z+v*height) for a,height,offset in
             [(w+k,h+k,0),(w,h,0),(w,h,depth),(w+k,h+k,depth)]]
             for u,v in profile],mt)


def _prang(m):
    b,d = m.mass,m.detail
    # Layered terraces. Local origin sits on the foundation, not the stairs.
    b.molding(0,0,0,1,1,.051,'aged',.011)
    b.molding(0,0,.050,.955,.955,.042,'laterite',.010)
    _prang_course(b,[(.091,.465),(.119,.458),(.147,.429)],'aged')
    _prang_course(b,[(.146,.429),(.166,.422),(.192,.426)],'laterite')
    _prang_course(b,[(.191,.426),(.204,.449),(.23,.449),(.252,.421)],'sandstone')
    _prang_course(b,[(.249,.400),(.319,.378),(.957,.357),(.997,.367)],'laterite')
    _prang_course(b,[(.940,.363),(.974,.378),(1.016,.379)],'aged')
    _prang_course(b,[(1.016,.378),(1.027,.400),(1.059,.401),(1.071,.387)],'sandstone')
    _prang_course(b,[(1.071,.385),(1.094,.411),(1.134,.410)],'laterite')
    for side in range(4):
        d.side = side
        for j in range(9):
            _eroded_block(d,(j-4)*.105,-m.rng.uniform(.482,.491),.067,
                          m.rng.uniform(.091,.104),.031,m.rng.uniform(.030,.049),
                          m.rng.choice(('aged','laterite','lithic')))
        for j in range(5):
            y = -.491+j*.017
            d.box(0,y,.102+j*.031,.294-j*.005,.026,.041,'sandstone' if j%2 else 'aged')
        # Distinct reveals and darker returns beside the entrance.
        d.box(0,-.393,.596,.346,.069,.681,'aged')
        if side == 0:
            _swing(m,0,-.457,.254,.217,.494,0,'walnut','door','sanctum',56)
            d.surround(0,-.441,.271,.181,.462,.018,.013,'lithic')
            for sign in (-1,1):
                d.box(sign*.052,-.442,.495,.008,.009,.393,'bronze')
        else:
            d.box(0,-.429,.499,.201,.018,.493,'lithic')
            d.surround(0,-.443,.269,.182,.482,.018,.032,'sandstone')
            for j in range(5):
                d.box(-.061+.03*j,-.446,.490,.012,.012,.378,'aged')
            d.pane(0,-.439,.31,.147,.371,'niche')
        for sign in (-1,1):
            x = sign*.151
            d.box(x,-.433,.53,.068,.076,.573,'laterite')
            d.box(x,-.476,.545,.042,.029,.494,'sandstone')
            for z in (.282,.309,.746,.780):
                d.box(x,-.451,z,.082,.094,.022,'sandstone' if z>.32 else 'aged')
            d.box(sign*.228,-.321,.590,.09,.068,.658,'laterite')
            d.box(sign*.228,-.357,.592,.053,.033,.578,'aged')
            for k in range(7):
                z=.323+k*.086
                _eroded_block(d,sign*.229,-m.rng.uniform(.378,.389),z,.049,.021,.080,
                              m.rng.choice(('laterite','sandstone','aged','laterite')))
        d.box(0,-.439,.785,.343,.101,.059,'sandstone')
        d.box(0,-.454,.825,.365,.084,.032,'aged')
        d.box(0,-.451,.847,.388,.089,.019,'sandstone')
        d.prism([(-.178,.842),(.178,.842),(.119,1.005),(0,1.143),(-.119,1.005)],
                -.443,.119,'aged')
        _ogive(d,0,-.478,.841,.158,.258,.031,.044,'sandstone')
        _ogive(d,0,-.478,.848,.114,.183,.018,.040,'laterite')
        d.prism([(-.051,.867),(.051,.867),(.047,.933),(0,.972),(-.047,.933)],
                -.474,.045,'lithic')
        for x in (-.082,0,.082):
            d.box(x,-.494,.782,.036,.017,.032,'laterite')
    d.side = 0
    # Corbelled upper tower. Each successive false storey steps inward,
    # while shoulder stones keep the outline vertical near the sanctuary.
    tiers = [(1.125,.381,.212),(1.337,.351,.202),(1.539,.311,.188),
             (1.727,.270,.168),(1.895,.225,.152),(2.047,.176,.125),
             (2.172,.132,.113)]
    for j,(z,r,h) in enumerate(tiers):
        upper = tiers[j+1][1] if j+1 < len(tiers) else .091
        _prang_course(b,[(z,r),(z+h*.13,r*1.021),(z+h*.23,r*.974)],'sandstone')
        _prang_course(b,[(z+h*.22,r*.973),(z+h*.79,upper*.96),(z+h*.95,upper)],'laterite')
        _prang_course(b,[(z+h*.86,upper*.966),(z+h*.91,upper*1.04),
                         (z+h,upper*1.04)],'aged')
        for side in range(4):
            d.side = side
            # The small ridge points define the silhouette at screen scale.
            for sign in (-1,1):
                x = sign*r*.655
                d.box(x,-r*.716,z+.33*h,r*.194,.095,h*.45,'aged')
                d.prism([(x-r*.092,z+h*.49),(x+r*.092,z+h*.49),
                         (x+r*.053,z+h*.79),(x,z+h*.99),(x-r*.053,z+h*.79)],
                        -r*.862,.067,'sandstone' if j%3==0 else 'laterite')
            d.prism([(-.256*r,z+.21*h),(.256*r,z+.21*h),(.185*r,z+.70*h),
                     (0,z+1.085*h),(-.185*r,z+.70*h)],-r*1.016,.077,'aged')
            light = 'middle' if j < 3 else 'niche'
            d.pane(0,-r*1.020,z+.25*h,.222*r,.343*h,light if j%2==0 else 'lithic')
            if j<5:
                _ogive(d,0,-1.053*r,z+.416*h,.179*r,.542*h,.036*r,.045,'sandstone')
            for v in (-.152,.152):
                d.box(v*r,-r*1.035,z+h*.355,.056*r,.028,h*.299,'sandstone')
    d.side = 0
    b.lathe(0,0,[(2.272,.092),(2.306,.102),(2.335,.087),(2.353,.073),
                 (2.366,.081),(2.402,.073),(2.429,.046)],'laterite',12,False)
    b.lathe(0,0,[(2.423,.049),(2.438,.054),(2.455,.051),(2.469,.042),
                 (2.484,.046),(2.509,.041),(2.519,.029),(2.548,.024)],'aged',10,False)
    b.lathe(0,0,[(2.310,.092),(2.316,.106),(2.326,.098)],'aged',12,False)


def build(kind,seed=0):
    """Create an independent zero-state miniature. Call .wake(t) to animate."""
    factory = {'cafe':_cafe, 'house':_house, 'arcade':_arcade, 'prang':_prang}
    if kind not in factory:
        raise ValueError('Choose cafe, house, arcade or prang')
    miniature = Miniature(kind,seed)
    factory[kind](miniature)
    return miniature.finalize()
