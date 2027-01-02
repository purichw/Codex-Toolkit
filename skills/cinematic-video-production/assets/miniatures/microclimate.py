"""Microclimate around the cup. Whole volumes and a fully articulated foreground
Arabica cutting, generated from the two design passes in nature.json and witness.json.
"""
from pathlib import Path
import json
from studio import *
here=Path(__file__).resolve().parent
arabica=json.loads((here/'nature.json').read_text())['mm']['arabica']
story=json.loads((here/'witness.json').read_text())
mist=story['01_BREATHING_FOG']
plant=story['02_ARABICA_WITNESS']
class Vapour:
    def __init__(self,C):
        collection('09 | Steam at the waterline')
        data=bpy.data.materials.new('Barometric veil | moving vapour')
        data.use_nodes=True
        nodes=data.node_tree.nodes
        nodes.clear()
        output=n(data,'OutputMaterial')
        ray=n(data,'VolumeScatter',Color=(.829,.854,.862,1),Anisotropy=.321)
        plug(data,ray.outputs[0],output.inputs['Volume'])
        def feed(a,b):
            if hasattr(a,'node'):plug(data,a,b)
            else:b.default_value=a
        def op(name,a,b):
            k=n(data,'Math');k.operation=name
            feed(a,k.inputs[0]);feed(b,k.inputs[1])
            return k.outputs[0]
        def vector(name,a,b):
            k=n(data,'VectorMath');k.operation=name
            feed(a,k.inputs[0]);feed(b,k.inputs[1])
            return k
        def remap(a,lo,hi,left=0,right=1):
            k=n(data,'MapRange')
            k.clamp=True;k.interpolation_type='SMOOTHERSTEP'
            for i,x in enumerate([a,lo,hi,left,right]):feed(x,k.inputs[i])
            return k.outputs[0]
        coords=n(data,'TexCoord')
        uv=coords.outputs['Generated']
        axes=n(data,'SeparateXYZ')
        plug(data,uv,axes.inputs[0])
        h=axes.outputs['Z']
        radial=vector('SUBTRACT',uv,(.5,.5,0)).outputs[0]
        radius=vector('MULTIPLY',radial,(2.11,2.16,0)).outputs[0]
        mag=n(data,'VectorMath');mag.operation='LENGTH';feed(radius,mag.inputs[0])
        height=remap(h,0,.133)
        envelope=op('MULTIPLY',height,op('POWER',op('SUBTRACT',1.,h),1.383))
        envelope=op('MULTIPLY',envelope,remap(mag.outputs['Value'],.241,1.027,1.,0.))
        pos=coords.outputs['Object']
        drift=vector('ADD',pos,(0,0,0))
        self.shift=drift.inputs[1]
        warp=n(data,'TexNoise',Scale=5.883,Detail=2.194,Roughness=.69)
        feed(drift.outputs[0],warp.inputs[0])
        curl=vector('MULTIPLY',warp.outputs['Color'],(.156,.142,.11)).outputs[0]
        flow=vector('ADD',drift.outputs[0],curl).outputs[0]
        result=0
        for k,weight in zip(mist['volume']['noiseScale'],mist['volume']['weights']):
            o=n(data,'TexNoise',Scale=k,Detail=2.4,Roughness=.59)
            feed(flow,o.inputs[0])
            result=op('ADD',result,op('MULTIPLY',o.outputs[0],weight))
        air=op('MULTIPLY',envelope,remap(result,.342,.643))
        self.density=n(data,'Math');self.density.operation='MULTIPLY'
        feed(air,self.density.inputs[0])
        self.density.inputs[1].default_value=3.31
        feed(self.density.outputs[0],ray.inputs['Density'])
        # Closed boundaries. The radius and centre both evolve, so the curl
        # changes illumination on the actual quay, trees and back of the cup.
        self.streams=[]
        N=mist['sides'];M=mist['rings']
        self.u=np.linspace(0,1,M)[:,None]
        self.theta=(np.arange(N)*tau/N)[None,:]
        f=grid(N,M)+[tuple(range(N-1,-1,-1)),tuple(range(N*M-N,N*M))]
        for i,(x,y,z,h,r) in enumerate(mist['plumes_xyz_height_radius']):
            q=obj('Steam | vent %i'%i,at=(x,y,z))
            o=mesh('Steam | chamber %i'%i,[(0,0,0)]*(N*M),f,data,q,False)
            self.streams.append((o,h,r))
        self.set(0)
    def set(self,f):
        t=f/30.;u=self.u;p=self.theta
        self.shift.default_value=(-.052*t,-.0133*t,-.157*t)
        self.density.inputs[1].default_value=(3.71+1.32*gauss((f-31)/10.7)+.414*sin(.178*f))*float(os.environ.get('STEAM','1'))
        for i,(mesh,h,r) in enumerate(self.streams):
            onset=sm(31+i*1.66,71,f)
            lead=gauss((f-37-2*i)/14)
            height=u*h*(1+lead*.286-.071*onset)
            x=.096*u*u+.031*u*np.sin(8*u-1.9*t+i)
            y=.054*u*np.sin(5*u-1.32*t+i*2.33)
            w=r*(.443+1.19*u)*(1+.203*np.sin(11*u-2*t+i))
            w*=1+lead*.193
            x+=(i%2*2-1)*(.022*lead+.039*onset)*u
            w=w*(1+.064*np.cos(6*p+3.26*u-2*t))
            v=np.stack([x+w*np.cos(p),y+w*np.sin(p),height+.0*p],axis=2)
            mesh.data.vertices.foreach_set('co',v.astype('f').ravel());mesh.data.update()
        return dict(steam=float(self.density.inputs[1].default_value))
class Arabica:
    def __init__(self,C):
        collection('10 | Coffee blossom')
        rng=Random(190416)
        life=mat('Fresh shoot | underside',plant['colors']['young'],.32,coat=.24)
        leafmat=patina(mat('Fresh leaf | late winter',plant['colors']['leaf'],.369,coat=.41),289,.000024,.26,(1,2.4,.36),colors=(0x142709,0x3e6721))
        vein=mat('Waxed leaf | midrib',0x789149,.443,.012,coat=.143)
        bark=patina(mat('Coffea arabica | bark',0x4b3516,.461),143,.00011,.36,(5,2,.3),colors=(0x342114,0x765635))
        skin=patina(mat('Ripe | cherry',0x9c0f09,.31,0,.015,.461),111,.00016,.204,colors=(0x6d0b0c,0xeb3d16))
        almost=mat('Unripe | persimmon',0xac360a,.287,coat=.252)
        white=mat('Coffee flower | corolla',plant['colors']['flower'],.428,glow=.042)
        pollen=mat('Anther | pollen',0xf7b732,.45)
        self.root=obj('Arabica | cut stem',at=(.084,.092,-.018))
        self.nodes=[]
        points=plant['branch_xyz_radius']
        for i,(x,y,z,r) in enumerate(points):
            node=obj('Node %02d'%i,at=(x,y,z),par=self.root)
            self.nodes.append(node)
            if i:
                p=points[i-1];radius=arabica['stem_xyz_radius'][i-1][3]*.00135
                rod('Arabica | stem',p[:3],(x,y,z),radius,bark,self.root,10,r)
                bead('Arabica | collar',(x,y,z),r*1.32,life,self.root,10)
        self.leaves=[]
        for j,(i,yaw,lift,length,width) in enumerate(plant['leaf_node_azimuth_elevation_length_width']):
            leaf=obj('Leaf | petiole',par=self.nodes[i])
            angle=math.radians(yaw);twist=rng.uniform(.157,.39)
            leaf.rotation_euler=(rng.uniform(-.55,.55),-math.radians(lift),angle)
            self.leaves.append((leaf,leaf.rotation_euler.copy(),j))
            def edge(u,t):
                k=max(0.,sin(u*pi))
                widthProfile=.5*width*k**.78*(1+.044*sin(33*u+.53*j))
                if j==2 and t<0:widthProfile*=1-.34*gauss((u-.77)/.049)
                sag=(-.026*u*u+.0035*k+.0023*t*t*k+.00181*sin(17*u+.12*j)*t*k)*(length/.137)
                return V((.01+length*u,widthProfile*t,sag+twist*u*widthProfile*t))
            pts=[edge(u,t) for u in np.linspace(0,1,38) for t in np.linspace(-1,1,9)]
            mesh('Leaf | blade',pts,grid(9,38,False),life if i==4 else leafmat,leaf)
            tube('Leaf | midrib',[V((0,0,0))]+[edge(u,0)+Z*.0004 for u in np.linspace(0,.984,24)],.00071,vein,leaf,res=1)
            for side in (-1,1):
                for k in range(9):
                    start=.043+.093*k
                    tube('Leaf | lateral vein',[edge(start+.141*t,side*t)+Z*.00028 for t in np.linspace(0,.921,6)],.00019,vein,leaf,res=0)
        self.fruits=[]
        for i,num in zip(arabica['fruit_nodes'],[6,5]):
            node=obj('Fruit | raceme',par=self.nodes[i]);self.fruits.append((node,i))
            for a in range(num):
                t=2.3999*a
                delta=V((cos(t)*.019,-.012+.006*sin(t*2),sin(t)*.014-.009))
                rod('Fruit | stem',V(),delta,.00118,vein,node,6)
                r,h=[x*.000583 for x in arabica['fruit_diameter_length']]
                o=bead('Fruit | ripe',delta,(r,r,h),skin if a>0 else almost,node,20)
                o.rotation_euler.y=rng.uniform(-.562,.764)
                bead('Fruit | eye',delta-Z*h,(.0011,.0011,.00047),bark,node,9)
        for i in arabica['flower_nodes']:
            for b in range(4 if i==3 else 2):
                t=tau*b/4+.6
                o=obj('Blossom | node',par=self.nodes[i])
                o.rotation_euler=(1.219+.54*sin(t),.665*cos(t),rng.uniform(0,tau))
                p=V((.014*sin(t),.014*cos(t),.009))
                rod('Flower | throat',V(),p,.00181,life,o,9,.00293)
                for k in range(arabica['petals']):
                    a=2*pi*k/5
                    petal=bead('Flower | single petal',p+V((.0059*cos(a),.0059*sin(a),.00117)),(.0068,.00257,.00085),white if k or b else C.cream,o,N=10)
                    petal.rotation_euler=(.233, -.216, a)
                    bead('Flower | anther',p+V((.0021*cos(a),.0021*sin(a),.004)),.000825,pollen,o,7)
        self.edge=lamp('Arabica | amber rim',(-.58,-1.33,.667),.75,0xffb152,.12,(-.64,-1.623,.413),height=.26)
    def set(self,f):
        t=f/30
        for leaf,v,j in self.leaves:
            w=.043*sin(4.2*t+.715*j)+.136*gauss((f-32-2*j)/9.)
            leaf.rotation_euler.y=v.y+w
            leaf.rotation_euler.x=v.x+.571*w
        for o,i in self.fruits:
            o.rotation_euler.y=.07*cos(4.31*t+i)+.232*gauss((f-35-i*2)/8.3)
        self.edge.data.energy=.478+.667*gauss((f-34)/13)
        return dict(sprig_bend=self.leaves[0][0].rotation_euler.y)
