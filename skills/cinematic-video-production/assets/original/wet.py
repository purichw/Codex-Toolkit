"""Cycles surfaces in metres. Apply scale before choosing pore spacing."""
from studio import mat, bs, n, plug, lin


def liquid(name='Rain', tint=0xeaf5f9, rough=.029, ior=1.333):
    """Dielectric. Use on a closed outward-facing mesh with a visible bed and lip."""
    return mat(name,tint,rough,metal=0.,trans=1.,ior=ior)


def timber(name, tones, along='X', damp=.0):
    """Sawn grain with separate directional pores. Offset per object."""
    if along not in ('X','Y','Z') or not 0. <= damp <= 1.:
        raise ValueError('choose local X/Y/Z axis and dampness from 0 to 1')
    material=mat(name,tones[0],rough=.47,coat=.19*damp)
    def node(t,**kw):return n(material,t,**kw)
    def link(a,b):plug(material,a,b)
    tex=node('TexCoord').outputs['Object']
    shift=node('VectorMath')
    shift.operation='ADD'
    link(tex,shift.inputs[0])
    off=node('Math')
    off.operation='MULTIPLY'
    off.inputs[1].default_value=5.61
    link(node('ObjectInfo').outputs['Random'],off.inputs[0])
    link(off.outputs[0],shift.inputs[1])
    direction=node('VectorMath')
    direction.operation='MULTIPLY'
    direction.inputs[1].default_value={'X':(.25,5.3,7.),'Y':(5.,.25,6.),'Z':(5.,6.8,.239)}[along]
    link(shift.outputs[0],direction.inputs[0])
    wash=node('TexNoise',Scale=3.15,Detail=5.,Roughness=.57,Distortion=.41)
    link(direction.outputs[0],wash.inputs['Vector'])
    bands=node('TexWave',Scale=1.48,Distortion=5.39,Detail=3.8)
    bands.wave_type='BANDS'
    bands.bands_direction='Y' if along=='X' else 'X'
    link(direction.outputs[0],bands.inputs['Vector'])
    mix=node('MixRGB')
    mix.inputs[0].default_value=.173
    mix.blend_type='MULTIPLY'
    link(wash.outputs['Fac'],mix.inputs[1])
    link(bands.outputs['Fac'],mix.inputs[2])
    finish=node('ValToRGB')
    for item,cut,color in zip(finish.color_ramp.elements,(.237,.695),tones):
        item.position=cut
        item.color=lin(color)
    link(mix.outputs[0],finish.inputs['Fac'])
    link(finish.outputs[0],bs(material).inputs['Base Color'])
    pores=node('TexNoise',Scale=49.,Detail=2.3,Roughness=.589)
    link(direction.outputs[0],pores.inputs['Vector'])
    grain=node('Bump',Strength=.29,Distance=.00092)
    link(mix.outputs[0],grain.inputs['Height'])
    tooth=node('Bump',Strength=.31,Distance=.00017)
    link(pores.outputs[0],tooth.inputs['Height'])
    link(grain.outputs['Normal'],tooth.inputs['Normal'])
    link(tooth.outputs['Normal'],bs(material).inputs['Normal'])
    spread=node('MapRange')
    for i,f in enumerate((.26,.71,.297-.187*damp,.597-.148*damp),1):
        spread.inputs[i].default_value=f
    link(wash.outputs[0],spread.inputs[0])
    link(spread.outputs[0],bs(material).inputs['Roughness'])
    return material


def speckle(material, pigment, scale=134., threshold=.687):
    """Rare iron inclusions, independent of the underglaze roughness."""
    base=bs(material).inputs['Base Color']
    original=base.links[0].from_socket if base.is_linked else None
    tx=n(material,'TexCoord')
    dots=n(material,'TexNoise',Scale=scale,Detail=1.94,Roughness=.64)
    plug(material,tx.outputs['Object'],dots.inputs['Vector'])
    shape=n(material,'MapRange')
    shape.clamp=True
    for i,f in enumerate((threshold,threshold+.063,0.,.89),1):shape.inputs[i].default_value=f
    plug(material,dots.outputs[0],shape.inputs[0])
    color=n(material,'MixRGB')
    plug(material,shape.outputs[0],color.inputs[0])
    if original:plug(material,original,color.inputs[1])
    else:color.inputs[1].default_value=base.default_value[:]
    color.inputs[2].default_value=lin(pigment)
    plug(material,color.outputs[0],base)
    return material


def tracked_timber(base, footsteps):
    """Project damp treads into timber colour and roughness. Gaps remain clear.

    Place empty objects on the floor with local +Y along the path, +Z up.
    This material is assigned only to the fixed flooring. The marks do not
    float over unsupported space and cannot cast shadows like solid props.
    """
    m=base.copy()
    m.name='Sawn floor | tracked rain'
    def node(t,**kw):return n(m,t,**kw)
    def link(a,b):plug(m,a,b)
    def op(kind,a,b):
        u=node('Math')
        u.operation=kind
        for i,v in enumerate([a,b]):
            if isinstance(v,(float,int)):u.inputs[i].default_value=v
            else:link(v,u.inputs[i])
        return u.outputs[0]
    def oval(uv,x,y,w,h):
        u=node('VectorMath');u.operation='SUBTRACT'
        link(uv,u.inputs[0]);u.inputs[1].default_value=(x,y,0.)
        v=node('VectorMath');v.operation='MULTIPLY'
        link(u.outputs[0],v.inputs[0]);v.inputs[1].default_value=(1/w,1/h,35.)
        z=node('VectorMath');z.operation='LENGTH'
        link(v.outputs[0],z.inputs[0])
        return z.outputs['Value']
    position=node('NewGeometry').outputs['Position']
    dirt=node('TexNoise',Scale=74.,Detail=4.2,Roughness=.62,Distortion=.22)
    link(position,dirt.inputs['Vector'])
    variation=node('TexNoise',Scale=18.,Detail=3.2,Roughness=.67,Distortion=.16)
    link(position,variation.inputs['Vector'])
    damp=0.
    for index,anchor in enumerate(footsteps):
        coords=node('TexCoord')
        coords.object=anchor
        uv=coords.outputs['Object']
        side=1 if index%2 else -1
        front=oval(uv,-side*.004,.053,.051,.077)
        heel=oval(uv,side*.004,-.086,.039,.043)
        arch=oval(uv,side*.025,-.016,.013,.073)
        dist=op('MINIMUM',op('MINIMUM',front,heel),arch)
        parts=node('SeparateXYZ')
        link(uv,parts.inputs[0])
        z=op('ADD',parts.outputs[1],op('MULTIPLY',.29,op('ABSOLUTE',parts.outputs[0],0.)))
        notch=op('LESS_THAN',op('SINE',op('MULTIPLY',z,224.),0.),-.64)
        distance=op('ADD',dist,op('MULTIPLY',.387,notch))
        wet=op('SUBTRACT',1.38,op('ADD',distance,op('MULTIPLY',.861,dirt.outputs[0])))
        damp=op('MAXIMUM',damp,op('MULTIPLY',wet,2.05-.159*index))
    damp=op('MINIMUM',.96,op('MULTIPLY',damp,op('ADD',.536,variation.outputs[0])))
    for slot,tint in [('Base Color',lin(0x1e1511)),('Roughness',(.096,.096,.096,1.))]:
        socket=bs(m).inputs[slot]
        mix=node('MixRGB')
        link(damp,mix.inputs[0])
        link(socket.links[0].from_socket,mix.inputs[1])
        mix.inputs[2].default_value=tint
        link(mix.outputs['Color'],socket)
    return m
