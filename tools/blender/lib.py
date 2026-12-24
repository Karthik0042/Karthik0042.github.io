import bpy, bmesh, numpy as np, math, random, sys
from mathutils import Vector
V=lambda *a: np.array(a,float)
def nrm(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
M={}; _sph={}
def P(name,col,metal=0,rough=.25,emit=0,ecol=None,coat=0,**kw):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    s=lambda k,v: b.inputs[k].__setattr__('default_value',v)
    s('Base Color',(*col,1)); s('Metallic',metal); s('Roughness',rough); s('Coat Weight',coat); s('Coat Roughness',.05)
    if emit: s('Emission Color',(*(ecol or col),1)); s('Emission Strength',emit)
    for k,v in kw.items(): s(k.replace('_',' '),v)
    M[name]=m; return m
def ghost(name,col,edge=.8,base=.06,blend=.45):
    """thin translucent shell: clear face-on, lit at the rim"""
    m=P(name,col,rough=.18,coat=.6); nt=m.node_tree; n=nt.nodes; b=n['Principled BSDF']; o=n['Material Output']
    t=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); l=n.new('ShaderNodeLayerWeight'); l.inputs[0].default_value=blend
    r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=base; r.inputs[4].default_value=edge
    nt.links.new(l.outputs['Facing'],r.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(b.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); return m
def setup(w,h,cam,target=(0,0,0),lens=50,shift=0,shifty=0,key=1.,fs=None,focus=None,scale=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); _sph.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Standard'
    s.cycles.max_bounces=8; s.cycles.transparent_max_bounces=24; s.cycles.sample_clamp_indirect=4
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; n=wd.node_tree.nodes; bg=n['Background']
    lp=n.new('ShaderNodeLightPath'); mr=n.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.0025
    wd.node_tree.links.new(lp.outputs['Is Camera Ray'],mr.inputs[0]); wd.node_tree.links.new(mr.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,1,1,1)
    c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera=c
    c.location=cam; c.rotation_euler=(Vector(target)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    c.data.lens=lens; c.data.shift_x=shift; c.data.shift_y=shifty
    if fs: c.data.dof.use_dof=True; c.data.dof.aperture_fstop=fs; c.data.dof.focus_distance=focus or np.linalg.norm(np.array(cam)-np.array(target))
    P('gold',(.83,.56,.07),1,.2); P('white',(.8,.79,.76),0,.22,coat=.5); P('crimson',(.5,.006,.025),0,.22,coat=.6)
    P('ivory',(.72,.62,.44),0,.25,coat=.4); P('black',(.012,.012,.014),0,.12,coat=1); P('silver',(.7,.71,.73),1,.22)
    # studio rig in camera space
    k=key*scale**2; R=c.rotation_euler.to_matrix(); T=Vector(target)
    for loc,e,sz,col in [((-6,6,7),700,3,(1,.97,.92)),((7,2,5),260,2.5,(1,.95,.88)),((3,5,-8),750,4,(1,.93,.8)),((-7,-3,-5),260,3,(.85,.9,1))]:
        area(T+R@(Vector(loc)*scale),T,e*k,sz*scale,col)
def area(loc,tgt,e,size,col=(1,1,1),cam=False):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; l.shape='DISK'
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def point(loc,e,r=.1,col=(1,1,1)):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.shadow_soft_size=r; l.color=col
    o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.visible_camera=False; return o
def link(o): bpy.context.scene.collection.objects.link(o); return o
def ball(p,r,mat,sc=(1,1,1),rot=None):
    if mat not in _sph:
        me=bpy.data.meshes.new('s'); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1); b.to_mesh(me); b.free()
        for f in me.polygons: f.use_smooth=True
        me.materials.append(M[mat]); _sph[mat]=me
    o=link(bpy.data.objects.new('s',_sph[mat])); o.location=p; o.scale=[r*x for x in sc]
    if rot is not None: o.rotation_euler=rot
    return o
def tube(pts,r,mat,cyc=False,radii=None,res=5):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.points.foreach_set('co',np.c_[np.array(pts,float),np.ones(len(pts))].ravel()); s.use_cyclic_u=cyc; s.use_smooth=True
    if radii is not None: s.points.foreach_set('radius',np.array(radii,float))
    c.materials.append(M[mat]); return link(bpy.data.objects.new('t',c))
def cap(a,b,r,mat):
    tube([a,b],r,mat); ball(a,r,mat); ball(b,r,mat)
def mesh(vs,fs,mat,smooth=True):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    for f in me.polygons: f.use_smooth=smooth
    if mat: me.materials.append(M[mat])
    return link(bpy.data.objects.new('m',me))
def sweep(C,W,w,t,mat,K=20):
    """rounded flat ribbon along C, width direction W"""
    C=np.array(C,float); n=len(C); T=np.gradient(C,axis=0); w=np.broadcast_to(w,(n,)); vs=[];fs=[]
    a=np.linspace(0,2*np.pi,K,endpoint=False); ca=np.sign(np.cos(a))*abs(np.cos(a))**.6; sa=np.sign(np.sin(a))*abs(np.sin(a))**.6
    for i in range(n):
        tt=nrm(T[i]); ww=W[i] if np.ndim(W)==2 else W; ww=nrm(ww-tt*np.dot(ww,tt)); nn=np.cross(tt,ww)
        vs+=list(C[i]+np.outer(ca*w[i],ww)+np.outer(sa*t,nn))
    for i in range(n-1):
        for j in range(K): fs.append((i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j))
    fs+=[tuple(range(K))[::-1],tuple(range((n-1)*K,n*K))]; return mesh(vs,fs,mat)
def frame(ax):
    ax=nrm(ax); u=nrm(np.cross(ax,(0,.31,1) if abs(ax[2])<.9 else (0,1,0))); return ax,u,np.cross(ax,u)
def helix(a,b,r,turns,mat,w=.17,t=.045,ph=0):
    a=V(*a);b=V(*b); ax,u,v=frame(b-a); n=int(turns*40); s=np.linspace(0,1,n)[:,None]; th=ph+2*np.pi*turns*s
    C=a+(b-a)*s+r*(np.cos(th)*u+np.sin(th)*v); taper=np.clip(np.minimum(s,1-s)[:,0]*turns*4,.25,1)
    sweep(C,ax,w*taper,t,mat); return (C[0],nrm(C[0]-C[2])),(C[-1],nrm(C[-1]-C[-3]))
def strand(a,b,wd,mat,w=.17,t=.05,bend=.12,twist=.5):
    a=V(*a);b=V(*b); s=np.linspace(0,1,70); d=nrm(b-a); wd=nrm(V(*wd)); nn=np.cross(d,wd)
    C=a+np.outer(s,b-a)+np.outer(np.sin(s*np.pi)*bend,nn)
    W=np.array([wd*np.cos(twist*(x-.5))+nn*np.sin(twist*(x-.5)) for x in s])
    ww=np.where(s<.76,w,np.where(s<.775,w+(s-.76)/.015*w*.95,w*1.95*(1-s)/.225+.03)); sweep(C,W,ww,t,mat)
    return (C[0],-d),(C[-1],d)
def loop(e0,e1,mat='white',r=.055,k=1.):
    p0,t0=e0;p1,t1=e1; L=np.linalg.norm(p1-p0)*k; s=np.linspace(0,1,50)[:,None]
    tube((2*s**3-3*s**2+1)*p0+(s**3-2*s**2+s)*L*t0+(-2*s**3+3*s**2)*p1-(s**3-s**2)*L*t1,r,mat)
def blobs(items,mat,res=.09,thr=.35):
    mb=bpy.data.metaballs.new('b'); mb.resolution=res; mb.render_resolution=res; mb.threshold=thr
    for p,r in items: e=mb.elements.new(); e.co=p; e.radius=r
    o=link(bpy.data.objects.new('b',mb)); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    for f in me.polygons: f.use_smooth=True
    me.materials.clear(); me.materials.append(M[mat]); return link(bpy.data.objects.new('bm',me))
def dna(n,p0,ax,mat_cols,R=1.,rise=.42,step=.6,ph=0,sr=.2,rr=.085,skip=()):
    ax,u,v=frame(ax); A=[];B=[]; p0=V(*p0)
    for i in range(n):
        c=p0+ax*rise*i; f=lambda t: c+R*(math.cos(t)*u+math.sin(t)*v)
        A.append(f(ph+i*step)); B.append(f(ph+i*step+2.35))
    for S in (A,B):
        d=np.linspace(0,n-1,n*8); ii=np.arange(n)
        S2=np.array(S); th=[]
        for x in d:
            i=min(int(x),n-2); th.append(S2[i]*(1-x+i)+S2[i+1]*(x-i))
        th=np.array(th); # push back onto the cylinder
        rel=th-p0; al=np.outer(rel@ax,ax); rad=rel-al; th=p0+al+rad/np.linalg.norm(rad,axis=1)[:,None]*R
        tube(th,.1,'white')
        for q in S: ball(q,sr,'gold')
    for i in range(n):
        if i in skip: continue
        m=(A[i]+B[i])/2; c1,c2=mat_cols[i%len(mat_cols)]; tube([A[i],m],rr,c1); tube([m,B[i]],rr,c2)
    return A,B
def icos(sub):
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1); b.verts.ensure_lookup_table(); return b
