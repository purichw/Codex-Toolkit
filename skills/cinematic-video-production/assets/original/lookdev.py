"""Optional Cycles tools for a new original stage. One scene unit is one metre."""
from math import isfinite
import bpy
from studio import mat, n, plug, bs, lin, lamp, V


def finish(name, colors, rough, patch, tooth, relief, *, grain=(1.,1.,1.),
           metal=0., coat=0., transmission=0., ior=1.48, coordinate='Object'):
    """Two different scales for colour and micro-roughness, independent bump.

    patch and tooth are local-space wavelength estimates. Apply scale first.
    Choose UV on deforming meshes with authored UVs, then use UV wavelengths.
    """
    if not (0 <= rough[0] <= rough[1] <= 1 and 0 < tooth < patch and
            0 <= relief < tooth and len(grain)==3 and min(grain)>0 and
            all(map(isfinite,(*rough,patch,tooth,relief,*grain)))):
        raise ValueError('check the material scales and roughness range')
    if coordinate not in {'Object','UV'}:
        raise ValueError('use local Object or an authored UV')
    a=mat(name,colors[0],sum(rough)/2,metal,coat=coat,trans=transmission,ior=ior)
    tx=n(a,'TexCoord').outputs[coordinate]
    base=n(a,'TexNoise',Scale=1./patch,Detail=3.7,Roughness=.55)
    plug(a,tx,base.inputs['Vector'])
    dye=n(a,'ValToRGB')
    for e,pos,tone in zip(dye.color_ramp.elements,(.18,.82),colors):
        e.position=pos
        e.color=lin(tone)
    plug(a,base.outputs['Fac'],dye.inputs['Fac'])
    plug(a,dye.outputs['Color'],bs(a).inputs['Base Color'])
    stretch=n(a,'VectorMath')
    stretch.operation='MULTIPLY'
    stretch.inputs[1].default_value=grain
    plug(a,tx,stretch.inputs[0])
    fine=n(a,'TexNoise',Scale=1./tooth,Detail=2.,Roughness=.43)
    plug(a,stretch.outputs[0],fine.inputs['Vector'])
    scratch=n(a,'MapRange')
    for i,k in enumerate((.23,.77,rough[0],rough[1]),1):
        scratch.inputs[i].default_value=k
    plug(a,fine.outputs['Fac'],scratch.inputs[0])
    plug(a,scratch.outputs[0],bs(a).inputs['Roughness'])
    if relief:
        height=n(a,'TexNoise',Scale=.61/tooth,Detail=2.6,Roughness=.58)
        plug(a,stretch.outputs[0],height.inputs['Vector'])
        micro=n(a,'Bump',Strength=.41,Distance=relief)
        plug(a,height.outputs['Fac'],micro.inputs['Height'])
        plug(a,micro.outputs['Normal'],bs(a).inputs['Normal'])
    return a


def diagnostic(scene, cam, look):
    """Called only inside a disposable Blender process, after posing.

    For ordinary Principled materials. Custom node groups, scripted lights and
    unusual volume graphs may still need a scene-specific diagnostic override.
    """
    from mathutils import Vector
    if look not in ('material','clay'):
        raise ValueError('invalid diagnostic')
    sources=[o for o in scene.objects if o.type=='LIGHT']
    muted=[]
    for m in list(bpy.data.materials):
        if not m.use_nodes: continue
        tree=m.node_tree
        for node in list(tree.nodes):
            sockets=[]
            if node.type=='BSDF_PRINCIPLED': sockets=['Emission Strength']
            if node.type=='EMISSION': sockets=['Strength']
            if node.type=='VOLUME_PRINCIPLED': sockets=['Density','Emission Strength']
            if node.type in ('VOLUME_SCATTER','VOLUME_ABSORPTION'): sockets=['Density']
            for name in sockets:
                s=node.inputs.get(name)
                if s is None: continue
                for link in list(s.links): tree.links.remove(link)
                muted.append(s)
    if look=='clay':
        scene.view_layers[0].material_override=mat('Study | warm grey',0xAAAAA8,.63)
    world=bpy.data.worlds.new('Study | skylight')
    world.use_nodes=True
    bg=world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value=(.66,.72,.8,1.)
    bg.inputs['Strength'].default_value=.39
    # Keep the same area sources fixed in world space throughout the sequence.
    # Directions are based on the first *rendered* pose of this diagnostic job.
    depth=max(.04,cam.data.dof.focus_distance)
    rot=cam.matrix_world.to_quaternion()
    pivot=cam.matrix_world.translation+rot@Vector((0,0,-depth))
    for name,dir_,ratio,sx,sy in [('Key',(-.62,.84,.52),24.,.47,.93),
                                  ('Edge',(.72,.34,-.28),14.,.105,.96)]:
        pos=pivot+(rot@V(dir_))*depth
        lamp('Study | '+name,pos,ratio*depth**2,0xfffaf5,sx*depth,pivot,height=sy*depth)

    def apply():
        scene.world=world
        scene.view_settings.exposure=0
        scene.render.use_compositing=False
        scene.render.use_sequencer=False
        cam.data.dof.use_dof=False
        for light in sources: light.hide_render=True
        for socket in muted: socket.default_value=0.
        bpy.context.view_layer.update()
    return apply
