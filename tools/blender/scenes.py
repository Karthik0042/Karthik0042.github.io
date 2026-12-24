from lib import *
B=(1600,686); C_=(1200,675)
random.seed(4); np.random.seed(4)
def hobbies():
    setup(*B,(0,-11,0),lens=47,shift=-.16,key=.8)
    m=P('amber',(1,.62,.16),0,.02,Transmission_Weight=1,IOR=1.18); nt=m.node_tree;n=nt.nodes;b=n['Principled BSDF'];o=n['Material Output']
    lp=n.new('ShaderNodeLightPath');t=n.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(1,.6,.2,1);mx=n.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0])
    va=n.new('ShaderNodeVolumeAbsorption');va.inputs[0].default_value=(1,.4,.02,1);va.inputs[1].default_value=.55;nt.links.new(va.outputs[0],o.inputs[1])
    bm=icos(6); vs=[]
    for v in bm.verts:
        p=np.array(v.co); k=1+.07*math.sin(2.1*p[0]+1.3*p[2]+.5)+.05*math.sin(3.7*p[2]-2*p[1])+.035*math.sin(5*p[0]+3*p[1]+1); vs.append(p*k*V(2.35,1.25,1.72))
    mesh(vs,[[v.index for v in f.verts] for f in bm.faces],'amber')
    # warm backdrop seen only through the resin
    P('glow',(0,0,0)); g=M['glow'].node_tree; e=g.nodes.new('ShaderNodeEmission'); gr=g.nodes.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; tc=g.nodes.new('ShaderNodeTexCoord'); cr=g.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color=(.05,.008,.0,1); cr.color_ramp.elements[1].color=(1,.62,.16,1); cr.color_ramp.elements[1].position=.95
    g.links.new(tc.outputs['Object'],gr.inputs[0]); g.links.new(gr.outputs[0],cr.inputs[0]); g.links.new(cr.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.5; g.links.new(e.outputs[0],g.nodes['Material Output'].inputs[0])
    bk=mesh([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],'glow'); bk.location=(0,2.6,.05); bk.scale=(2.5,1,1.95); bk.visible_camera=False
    P('bug',(.035,.012,.006),0,.3,coat=.8); P('leg',(.03,.01,.005),0,.4); ghost('wing',(.35,.15,.05),.75,.28)
    ball((.1,0,.28),.3,'bug',(1.15,.85,1)); ball((-.33,0,.12),.17,'bug'); ball((-.4,-.1,.15),.09,'crimson')
    for i in range(8):
        s=i/7; ball((.4+s*.95,0,.17-s*.42),.17*(1-.45*s**2),'bug',(1.05,.9,.9),(0,.42,0))
    tube([(-.42,0,.03),(-.75,-.03,-.3),(-1.02,-.05,-.62)],.022,'leg')
    for s in(-1,1): tube([(-.42,s*.05,.2),(-.65,s*.15,.38),(-.95,s*.22,.4)],.012,'leg')
    legs=[((-.05,.12),(-.5,.62),(-.95,-.1),(-1.2,-.85)),((.1,.1),(.05,.66),(-.35,-.35),(-.42,-1.02)),((.25,.1),(.8,.74),(1.0,-.45),(1.35,-1.0))]
    for y in(-1,1):
        for L in legs:
            q=[(x+(.1 if y>0 else 0),y*(.12+.16*i),z+(.09 if y>0 else 0)) for i,(x,z) in enumerate(L)]; tube(q,.026,'leg')
            for k in q[1:3]: ball(k,.032,'leg')
    for y,a in((-1,-.62),(1,-.4)): 
        w=ball((.2+.62*math.cos(a),y*.22,.4-.62*math.sin(a)),1,'wing',(.68,.02,.2),(y*.35,a,0))
    for i in range(14): 
        p=np.random.uniform(-1,1,3)*V(1.7,.5,1.1)
        if np.sum((p/V(2,1,1.4))**2)<.8: ball(p,random.uniform(.015,.045),'amberb') if 'amberb' in M else (P('amberb',(1,.8,.4),0,.1,.6),ball(p,.03,'amberb'))
def portfolio():
    setup(*B,(0,-12,1.2),lens=47,shift=-.17,fs=2.8*.5)
    e=[]
    e.append(helix((-2.3,.3,-1.5),(-1.7,-.1,1.5),.42,5,'gold',.2))
    ST=[strand((-.85,-.5,1.1),(-.75,-.5,-1.2),(1,.25,0),'crimson',.19),strand((-.25,-.35,-1.25),(-.2,-.35,1.2),(1,.2,0),'crimson',.19),strand((.38,-.25,1.2),(.36,-.25,-1.2),(1,.1,0),'crimson',.19),strand((.95,-.2,-1.2),(.98,-.2,1.15),(1,0,0),'crimson',.19)]
    e+=ST; e.append(helix((1.75,.5,1.6),(1.9,.2,-1.3),.42,5,'gold',.2,ph=2)); e.append(helix((1.2,1.4,-1.7),(-1.5,1.4,-.1),.4,5,'gold',.2)); e.append(helix((-1.1,1.5,1.55),(1.6,1.5,.9),.38,4.5,'gold',.19))
    for i in range(len(e)-1): loop(e[i][1],e[i+1][0],k=1.35)
    p,t=e[0][0]; loop((p,t),(p+V(-1.0,-.3,.5),V(-1,0,1))); p,t=e[-1][1]; loop((p,t),(p+V(1.1,-.2,-.5),V(1,0,-1)))
def experience():
    setup(*B,(-1.2,-15,4.2),(0,0,-.05),lens=48,shift=-.17,key=1.2,fs=1.6)
    P('ion',(1,.8,.45),0,.3,3.5,(1,.62,.2)); P('tail',(.62,.6,.56),0,.35,coat=.3)
    d=.44
    for i in range(-9,24):
        for j in range(0,9):
            x=i*d+(j%2)*d/2; y=-.25+j*d*.88
            if x*x+(y)**2<2.0**2: continue
            for s in(1,-1):
                z=s*1.42+.05*math.sin(x*1.7+y); xx=x+random.uniform(-.04,.04); ball((xx,y,z),.2,'gold')
                if j<3 or abs(x)<3:
                    for q in(-.075,.075):
                        ph=random.uniform(0,6); zz=np.linspace(0,1.22,9); tube([(xx+q+.035*math.sin(ph+k*5),y+.03*math.cos(ph+k*4),z-s*(.12+k)) for k in zz],.038,'tail',res=2)
    for k in range(4):
        a=k*math.pi/2+math.pi/4; R=lambda r,t,z:(r*math.cos(a+t),r*math.sin(a+t),z); m='crimson' if k%2 else 'white'
        es=[helix(R(1.5,-.42,1.9),R(1.45,-.3,-1.5),.24,6,m,.17,.045),helix(R(1.55,.3,-1.7),R(1.3,.42,1.7),.24,6,m,.17,.045),helix(R(1.0,.1,1.5),R(.62,0,.1),.2,3,'ivory',.14,.04),helix(R(.95,-.2,-.3),R(.85,.25,-2.3),.23,4.5,m,.17,.045)]
        for i in range(3): loop(es[i][1],es[i+1][0],m if m=='white' else 'crimson',.05,1.2)
    for z in(2.6,1.55,.75,-.1,-1.0,-2.5): ball((0,0,z),.17,'ion')
    point((0,0,.4),45,.2,(1,.65,.3)); point((0,-.1,-1.2),30,.2,(1,.65,.3))
def online():
    setup(*B,(0,-11,1.5),lens=36,shift=-.17,key=.8,fs=1.2,focus=9.2)
    P('hot',(1,.7,.2),0,.3,1.5,(1,.42,.09)); P('core',(.09,.001,.006),0,.3,coat=.3)
    R=1.75; rot=lambda p:(lambda x,y,z:V(x*.93-y*.37,x*.37+y*.93,z))(*p)
    bb=icos(2); bb.faces.ensure_lookup_table(); bb.faces.index_update(); N=[rot(nrm(f.calc_center_median()))*R for f in bb.faces]
    for q in N: ball(q,.13,'gold')
    for ed in bb.edges:
        i,j=[f.index for f in ed.link_faces]; tube([N[i],N[j]],.05,'white')
    ball((0,0,0),1.38,'core')
    for v in bb.verts:
        p=rot(nrm(v.co)); 
        if len(v.link_edges)==5:
            tube([p*1.3,p*2.25],.055,'white'); ball(p*2.32,.15,'hot'); ball(p*1.42,.2,'gold'); point(p*2.62,7,.1,(1,.6,.2))
            for f in v.link_faces: tube([p*1.5,N[f.index]],.03,'crimson')
        else: ball(p*1.45,.17,'crimson'); 
    for i in range(16):
        a=random.uniform(0,6.28); r=random.uniform(3,5.5); p=(r*math.cos(a),random.uniform(1,5),r*.55*math.sin(a))
        if p[0]>-3: ball(p,random.uniform(.03,.07),'hot')
def cv():
    setup(*B,(0,-12,.6),lens=42,shift=-.17,fs=1.2)
    for s in(1,-1):
        n=2600; t=np.linspace(-1,1,n); z=t*1.95+np.where(t>0,.1,0)*0; x=s*(.27+1.05*np.abs(t)**1.35); y=s*.12*np.ones(n)
        Cn=np.c_[x,y,z]; T=np.gradient(Cn,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; Y=np.tile(V(0,1,0),(n,1)); U=np.cross(T,Y)
        env=.24+.27*np.clip(np.abs(t)/.28,0,1)**1.2; env*=np.sqrt(np.clip((1.0-np.abs(t))/.13,0.02,1))
        for k,m in enumerate(('gold','white')):
            ph=np.cumsum(np.ones(n))*2*np.pi*17/n+k*np.pi+(0 if s>0 else 1)
            c2=Cn+(env*np.cos(ph))[:,None]*U+(env*np.sin(ph))[:,None]*Y
            # small secondary coil so it reads as fibre, not wire
            ph2=np.arange(n)*2*np.pi*230/n; rad=(c2-Cn)/env[:,None]
            c3=c2+.035*np.cos(ph2)[:,None]*rad+.035*np.sin(ph2)[:,None]*T
            tube(c3,.075 if m=='gold' else .062,m,res=4)
        tube(Cn[60:-60],.16,'black')
    for a in np.linspace(0,2*np.pi,14,endpoint=False): ball((.56*math.cos(a),.42*math.sin(a),0),.11,'crimson')
def cosmobiome():
    setup(*C_,(0,-10,2.3),(0,0,.75),lens=50,key=.75,fs=1.0,focus=9.6)
    m=P('mars',(.3,.075,.025),0,.95); nt=m.node_tree;n=nt.nodes; no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=10; tc=n.new('ShaderNodeTexCoord'); cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.1,.02,.008,1);cr.color_ramp.elements[1].color=(.5,.15,.05,1);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.75
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;bu.inputs['Distance'].default_value=.12
    nt.links.new(tc.outputs['Object'],no.inputs['Vector']);nt.links.new(no.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],n['Principled BSDF'].inputs[0]);nt.links.new(no.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],n['Principled BSDF'].inputs['Normal'])
    from mathutils import noise
    H=lambda x,y:.28*noise.noise(Vector((x*.35,y*.35,3)))+.1*noise.noise(Vector((x*1.3,y*1.3,1)))+.03*noise.noise(Vector((x*4,y*4,1)))+(.02*max(0,y-3)**1.5)
    nx,ny=300,240; X=np.linspace(-13,13,nx);Y=np.linspace(-8,14,ny); mesh([(x,y,H(x,y)) for y in Y for x in X],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],'mars')
    ghost('glass',(.85,.9,.88),.95,.10,.5); P('chl',(.75,.42,.05),0,.3,.25,(1,.5,.05),coat=.6)
    def diatom(p,L,r,rot):
        n=60;K=36; s=np.linspace(-1,1,n); prof=r*(1-np.abs(s)**1.8)**.9+.012; vs=[(L*x,q*math.cos(a),q*.7*math.sin(a)) for x,q in zip(s,prof) for a in np.linspace(0,6.283,K,endpoint=False)]
        root=bpy.data.objects.new('e',None); link(root); obs=[mesh(vs,[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(n-1) for j in range(K)],'glass')]
        for x in np.linspace(-.86,.86,23):
            q=r*(1-abs(x)**1.8)**.9+.004; obs.append(tube([(L*x,q*math.cos(a),q*.7*math.sin(a)) for a in np.linspace(0,6.283,30,endpoint=False)],.011,'silver',True,res=2))
        obs.append(tube([(L*x,0,.71*r*(1-abs(x)**1.8)**.9+.01) for x in s],.018,'gold',res=2))
        for x in(-.36,.36): obs.append(ball((L*x,0,0),1,'chl',(L*.24,r*.5,r*.33)))
        obs.append(ball((0,0,0),r*.34,'crimson'))
        for o in obs:o.parent=root
        root.location=p; root.rotation_euler=rot
    diatom((-.15,-.2,1.15),2.1,.62,(.5,-.33,.25)); diatom((-3.1,1.6,.62),1.35,.42,(.4,.1,-.6)); diatom((3.2,.9,.72),1.4,.42,(.5,-.5,-.5)); diatom((1.6,3.8,.75),1.2,.36,(.3,.15,.7))
    for i in range(46):
        x,y=random.uniform(-5,5),random.uniform(-3.6,4); a=random.uniform(0,3.14); l=.12; r=.055; z=H(x,y)+r*.8; d=V(math.cos(a)*l,math.sin(a)*l,0); cap(V(x,y,z)-d,V(x,y,z)+d,r,random.choice(['crimson','white','gold','crimson']))
    for i in range(60): 
        x,y=random.uniform(-7,7),random.uniform(-4,8); ball((x,y,H(x,y)+.01),random.uniform(.03,.13),'mars',(1,1.2,.7))
def dam():
    setup(*C_,(0,-11,1.4),lens=40,key=.8,fs=1.4)
    P('mark',(.35,.0,.015),0,.25,.95,(1,.0,.035)); P('prot',(.5,.42,.29),0,.3,coat=.35,Subsurface_Weight=.0)
    cols=[('white','crimson'),('ivory','black'),('crimson','white'),('black','ivory')]
    ax=nrm((1,0,.22)); A,Bs=dna(21,-ax*4.2,ax,cols,R=.95,ph=.4)
    ax,u,v=frame(ax); it=[]
    for k in range(17):
        a=math.radians(-108+k*13.5)  # clamp open toward camera
        for q in(-1.15,-.45,.3,1.0):
            r=1.75+random.uniform(-.1,.32); d=V(0,1,0)*math.cos(a)+V(0,0,1)*math.sin(a); it.append((tuple(ax*(q+random.uniform(-.15,.15))+d*r),random.uniform(.5,.92)))
    for q in((-.9,-1.0,1.75),(.7,-1.1,1.7),(-.6,-.9,-1.9),(.8,-1.0,-1.75),(0,-.3,2.2)): it.append((q,.62)) if q[1]<-5 else None
    blobs(it,'prot',.08,.3)
    p=min(A+Bs,key=lambda q:np.linalg.norm(q-V(.05,-1.0,.0))); d=nrm(p*V(0,1,1)); d=nrm(d+V(0,-1,.2)); tube([p,p+d*.5],.06,'white'); ball(p+d*.55,.2,'mark'); point(p+d*.95,14,.15,(1,.05,.08))
def quantum():
    setup(*C_,(5.2,-9.2,4.4),(0,0,-.1),lens=41,key=1.0)
    n=4; path=[(0,0,0)] ; import itertools
    path=[]
    for z in range(3):
        for y in(range(4) if z%2==0 else range(3,-1,-1)):
            fwd=(len(path)//3)%2==0
            for x in(range(3) if fwd else range(2,-1,-1)): path.append((x,y,z))
    S=set(path); dirs=[V(1,0,0),V(-1,0,0),V(0,1,0),V(0,-1,0),V(0,0,1),V(0,0,-1)]
    for _ in range(4000):  # backbite moves
        if random.random()<.5: path.reverse()
        e=path[-1]; q=tuple(int(c) for c in V(*e)+random.choice(dirs))
        if q in S and q!=path[-2]: i=path.index(q); path=path[:i+1]+path[i+1:][::-1]
    path=path[:32]; s=1.2; o=V(1,1.5,1); pos=[(V(*p)-o)*s for p in path]
    P('grid',(.1,.08,.05),0,.5,.05,(1,.85,.55))
    r=range(-1,4); lim=lambda k:(k)
    for a in range(-1,4):
        for b in range(-1,4):
            for f in(lambda t:(t,a+.5,b),lambda t:(a,t+.5,b),lambda t:(a,b+.5,t)):
                tube([(V(*f(-1))-o)*s,(V(*f(3))-o)*s],.0085,'grid',res=2)
    for a,b in zip(pos,pos[1:]): tube([a,b],.105,'crimson')
    for i,p in enumerate(pos): ball(p,.31,'gold' if random.random()<.55 else 'white')
def landscape():
    setup(*C_,(0,-10.5,7.0),(0,0,-1.0),lens=41,key=.5)
    P('orb',(1,1,1),0,.3,5,(1,.93,.82))
    f=lambda r,t:-3.1*np.exp(-(r/1.45)**2)+.0*r+(.17*np.cos(3*t+1.6*r)*np.exp(-((r-2)/1.0)**2)+.2*np.cos(5*t-2.2*r+1)*np.exp(-((r-2.9)/.8)**2)+.10*np.cos(9*t+r*4)*np.exp(-((r-2.4)/1.2)**2))+.16*np.cos(4.2*r)*np.exp(-((r-2.6)/1.4)**2)-.25*np.clip(r-3.3,0,9)**1.5
    nr,nt=220,400; vs=[];cols=[]
    for r in np.linspace(.001,4.6,nr):
        for t in np.linspace(0,2*np.pi,nt,endpoint=False): vs.append((r*math.cos(t),r*math.sin(t),float(f(r,t))))
    o=mesh(vs,[(i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j) for i in range(nr-1) for j in range(nt)],None)
    m=P('surf',(1,1,1),.55,.28,coat=.4); o.data.materials.append(m); nt_=m.node_tree;n=nt_.nodes;b=n['Principled BSDF']
    g=n.new('ShaderNodeNewGeometry');sx=n.new('ShaderNodeSeparateXYZ');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-3;mr.inputs[2].default_value=.35;cr=n.new('ShaderNodeValToRGB');E=cr.color_ramp.elements
    E[0].color=(.42,.004,.02,1);E[1].color=(.9,.6,.09,1);E[0].position=.2;E[1].position=.95;x=E.new(.68);x.color=(.62,.1,.025,1)
    L=nt_.links.new;L(g.outputs['Position'],sx.inputs[0]);L(sx.outputs[2],mr.inputs[0]);L(mr.outputs[0],cr.inputs[0])
    fr=n.new('ShaderNodeMath');fr.operation='PINGPONG';fr.inputs[1].default_value=.09;lt=n.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=.007;L(sx.outputs[2],fr.inputs[0]);L(fr.outputs[0],lt.inputs[0]);tm=n.new('ShaderNodeMath');tm.operation='LESS_THAN';tm.inputs[1].default_value=-.42;L(sx.outputs[2],tm.inputs[0]);ml=n.new('ShaderNodeMath');ml.operation='MULTIPLY';L(lt.outputs[0],ml.inputs[0]);L(tm.outputs[0],ml.inputs[1])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L(ml.outputs[0],mx.inputs[0]);L(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.05,.012,.006,1);L(mx.outputs[2],b.inputs[0])
    r,t=.62,1.75; z=float(f(r,t)); p=V(r*math.cos(t),r*math.sin(t),z)+V(0,-.2,.2); ball(p,.26,'orb'); point(p+V(0,-.3,.8),9,.25,(1,.9,.75))
    tr=[]
    for u in np.linspace(0,1,80):
        rr=3.1*(1-u)+.72*u; tt=.35+u*(t-.35); tr.append((rr*math.cos(tt),rr*math.sin(tt),float(f(rr,tt))+.06))
    tube(tr,.028,'white')
def grid():
    setup(*C_,(-3.2,-11,7.2),(0,.7,0),lens=72,key=.85,fs=1.6)
    P('tile',(.014,.014,.015),0,.42,coat=.12); P('tile2',(.04,.038,.036),0,.45,coat=.12); P('food',(.05,.8,.15),0,.3,.9,(.02,.75,.07))
    b=bmesh.new(); bmesh.ops.create_cube(b,size=.94); bmesh.ops.bevel(b,geom=b.edges[:],offset=.05,segments=3,affect='EDGES'); ms={}
    for k in('tile','tile2'):
        me=bpy.data.meshes.new(k); b.to_mesh(me); me.materials.append(M[k]); ms[k]=me
    cells=[(i,j) for i in range(-7,8) for j in range(-6,8)]
    for i,j in cells: o=link(bpy.data.objects.new('t',ms['tile' if (i+j)%2 else 'tile2'])); o.location=(i,j,-.47+random.uniform(-.04,.04))
    def lathe(prof,p,mat,K=40):
        prof=np.array(prof); c=np.arange(len(prof)); f=np.linspace(0,len(prof)-1,len(prof)*1)
        mesh([(p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]+z) for r,z in prof for a in np.linspace(0,6.283,K,endpoint=False)],[(i*K+q,i*K+(q+1)%K,(i+1)*K+(q+1)%K,(i+1)*K+q) for i in range(len(prof)-1) for q in range(K)],mat)
    def herb(x,y,a):
        # grazing piece: body, head, ears, four legs
        c,s=math.cos(a),math.sin(a); W=lambda u,v,z:(x+u*c-v*s,y+u*s+v*c,z)
        ball(W(0,0,.36),.23,'gold',(1.25,.9,.9),(0,0,a)); ball(W(.3,0,.5),.14,'gold',(1.15,.9,.95),(0,0,a))
        for v in(-.06,.06): ball(W(.24,v,.66),.045,'gold',(.7,.7,2.0))
        for u in(-.16,.16):
            for v in(-.11,.11): cap(W(u,v,.05),W(u,v,.25),.045,'gold')
        ball(W(-.3,0,.42),.06,'white')
    def pred(x,y,a):
        c,s=math.cos(a),math.sin(a); W=lambda u,v,z:(x+u*c-v*s,y+u*s+v*c,z)
        ball(W(-.05,0,.46),.25,'crimson',(1.5,.8,.85),(0,-.12,a)); ball(W(.38,0,.66),.18,'crimson',(1.2,.9,.9),(0,.1,a))
        for v in(-.1,.1): tube([W(.32,v,.76),W(.28,v*1.2,.98)],.07,'crimson',radii=[1,.05]); ball(W(.52,v*.7,.72),.03,'orbw')
        for u in(-.28,.2):
            for v in(-.13,.13): cap(W(u,v,.05),W(u,v,.35),.055,'crimson')
        tube([W(-.4,0,.5),W(-.6,0,.62),W(-.75,0,.85)],.06,'crimson',radii=[1,.8,.2])
    P('orbw',(1,.8,.4),0,.3,3)
    random.seed(11); 
    H=[(-3,1),(-1,2),(1,-1),(-2,-2),(3,2),(4,-1),(0,4),(-4,-1),(2,4),(-5,3),(5,3)]; PR=[(0,1),(2,0),(-3,-3.0),(-3,4)]
    for h in H: herb(*h,random.uniform(-.8,.8)+(0 if h[0]<0 else 3.0))
    pred(-.0,.0,-.35+.0); pred(2.0,1.0,2.6); pred(-2,3.0,-.6)
    occ=set(H)|{(0,0),(2,1),(-2,3)}
    for i,j in cells:
        if (i,j) not in occ and random.random()<.24: ball((i+random.uniform(-.2,.2),j+random.uniform(-.2,.2),.1),.085,'food')
def lrrk2():
    setup(*C_,(0,-11,2.6),lens=45,key=.9)
    ghost('surf',(.78,.5,.16),.6,.04,.4); P('nit',(.5,.006,.025),0,.2,coat=.6)
    it=[]; rng=np.random.RandomState(3)
    for k in range(230):
        d=nrm(rng.normal(size=3)); r=2.15+rng.uniform(-.25,.3); p=d*r*V(1.35,.95,.88)
        if d[1]<-.12 and abs(d[2]-.1)<.86 and abs(d[0])<.95: continue
        it.append((tuple(p),rng.uniform(.62,.9)))
    blobs(it,'surf',.09,.35)
    # fused bicyclic core + aryl ring + morpholine-like ring, in the ring plane then tilted
    s=.52; hexa=lambda cx,cy,a0:[(cx+s*math.cos(a0+i*math.pi/3),cy+s*math.sin(a0+i*math.pi/3)) for i in range(6)]
    h=s*math.sqrt(3)/2; at=[];bd=[]
    def add(p,c): 
        for i,(q,_) in enumerate(at):
            if np.hypot(q[0]-p[0],q[1]-p[1])<.05: return i
        at.append((p,c)); return len(at)-1
    def ring(cx,cy,het,a0=math.pi/6):
        I=[add(p,'crimson' if k in het else 'gold') for k,p in enumerate(hexa(cx,cy,a0))]
        for k in range(6): bd.append((I[k],I[(k+1)%6]))
        return I
    r1=ring(-h,0,{2,4}); r2=ring(h,0,set()); r3=ring(h+3*h*1.0,1.5*s,{5})
    r4=ring(-h-3*h/2*2/1.0,-1.5*s,{0,3}); bd.append((r2[0],r3[3])) ; bd.append((r1[3],r4[0]))
    T=lambda p,z=0:(lambda x,y:V(x*.94,-.25+y*.55-.25*x*.4-z*.8,.05+y*.80-x*.16+z*.55))(*p)
    P3=[T(p,.10*(-1)**i if abs(p[0])>1.1 and p[0]<0 else 0) for i,(p,_) in enumerate(at)]
    nb={i:[] for i in range(len(at))}
    for a,b in set(tuple(sorted(x)) for x in bd): tube([P3[a],P3[b]],.075,'white'); nb[a].append(b);nb[b].append(a)
    for i,(p,c) in enumerate(at):
        ball(P3[i],.185 if c=='gold' else .2,c)
        if len(nb[i])==2 and c=='gold':
            d=nrm(P3[i]*2-P3[nb[i][0]]-P3[nb[i][1]]); tube([P3[i],P3[i]+d*.42],.045,'white'); ball(P3[i]+d*.45,.1,'white')
    point((0,-1.6,1.6),60,.5,(1,.9,.75))
    P('hb',(1,.75,.3),0,.3,2.5,(1,.65,.2))
    for i in (r1[4],r4[3]):
        d=nrm(P3[i]*V(.6,0,1)+V(0,.3,0)); 
        for k in range(5): ball(P3[i]+d*(.34+.17*k),.03,'hb')
ALL=dict(hobbies=hobbies,portfolio=portfolio,experience=experience,online=online,cv=cv,cosmobiome=cosmobiome,**{'dam-toolkit':dam,'quantum-folding':quantum,'folding-landscape':landscape,'grid-ecosystem':grid},lrrk2=lrrk2)
if __name__=='__main__':
    import time,traceback
    mode=sys.argv[1]
    for k in sys.argv[2:] or ALL:
        t0=time.time()
        try:
            random.seed(4); np.random.seed(4); ALL[k](); s=bpy.context.scene
            if mode=='p': s.render.resolution_percentage=int(480/s.render.resolution_x*100); s.cycles.samples=12
            else: s.cycles.samples=32; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.06
            s.render.filepath=f'{mode}_{k}.png'; bpy.ops.render.render(write_still=True); print('OK',k,round(time.time()-t0,1),flush=True)
        except Exception: traceback.print_exc()
