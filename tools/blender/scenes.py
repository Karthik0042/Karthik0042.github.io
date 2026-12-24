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
    diatom((-.15,.1,.86),2.1,.62,(.5,-.33,.25)); diatom((-3.1,1.6,.42),1.35,.42,(.4,.1,-.6)); diatom((3.2,.9,.72),1.4,.42,(.5,-.5,-.5)); diatom((-1.5,5.2,.85),1.2,.36,(.3,.15,.7))
    # bacteria: uneven, slightly bent rods with a clear envelope, a nucleoid inside, fimbriae and some flagella
    for k,c,e in(('crimson',(.62,.02,.05),(.9,.04,.05)),('gold',(.85,.5,.1),(1,.5,.08)),('white',(.72,.76,.72),(.8,.85,.75))):
        ghost('mem_'+k,c,.9,.15,.42); P('nuc_'+k,tuple(x*.55 for x in c),0,.45,.18,e); P('hair_'+k,tuple(min(1,x*.8+.12) for x in c),0,.45)
    def bug(x,y,a,L,r,k,flag):
        seed=random.uniform(0,99); bend=random.uniform(-.35,.35); n=44;K=28; z=H(x,y)+r*1.0
        T=lambda s,off=(0,0):V(x+L*s*math.cos(a)-(bend*L*s*s+off[0])*math.sin(a),y+L*s*math.sin(a)+(bend*L*s*s+off[0])*math.cos(a),z+off[1])
        rod=lambda q,am:[(lambda s,rr:T(s*(1-.0),(rr*math.cos(t),rr*math.sin(t))))(s,q*r*max(0,1-max(0,(abs(s)*L-(L-r)))**2/r**2)**.5*(1+am*noise.noise(Vector((s*L*9/r*.1+seed,math.cos(t)*1.3,math.sin(t)*1.3)))+.06*math.sin(seed+s*5))) for s in np.sin(np.linspace(-math.pi/2,math.pi/2,n)) for t in np.linspace(0,2*np.pi,K,endpoint=False)]
        F=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(n-1) for j in range(K)]
        mesh(rod(1,.30),F,'mem_'+k)
        blobs([(tuple(T(c0+random.uniform(-.03,.03),(random.uniform(-.24,.24)*r,random.uniform(-.2,.2)*r))),r*random.uniform(.5,.75)) for c0 in np.linspace(-.6,.6,17)],'nuc_'+k,r*.2,.35)
        for _ in range(52):
            s=random.uniform(-.96,.96); t=random.uniform(-.5,3.64); rr=r*max(0,1-max(0,(abs(s)*L-(L-r)))**2/r**2)**.5; h=random.uniform(.45,.95)*r; w=random.uniform(-.25,.25)
            A=[T(s+(w+max(0,abs(s)-.8)*2*np.sign(s))*u*h/L,((rr*.95+h*u)*math.cos(t),(rr*.95+h*u)*math.sin(t)-.25*h*u*u)) for u in(0,.35,.7,1)]
            tube(A,r*.027,'hair_'+k,radii=[1,.9,.7,.4],res=1)
        if flag:
            sg=random.choice((-1,1)); q=[]
            for u in np.linspace(0,1,90):
                s=sg*(.97+u*3.0*min(1,.36/L)*1.1); am=r*.75*min(1,u*5); p=T(sg*.97)+(T(s)-T(sg*.97))*V(1,1,0); p2=p+V(-math.sin(a),math.cos(a),0)*am*math.sin(u*24); gz=H(p2[0],p2[1]); p2[2]=max(gz+r*.12,z*(1-u)+(gz+r*.3)*u+am*.5*math.cos(u*24)); q.append(p2)
            tube(q,r*.085,'hair_'+k,radii=np.linspace(1,.5,90),res=2)
    put=[]; tries=0
    while len(put)<30 and tries<4000:
        tries+=1; x,y=random.uniform(-4.6,4.6),random.uniform(-4.3,3.6)
        if any(math.hypot(x-p,(y-q))<1.0 for p,q in put) or (abs(y+.2)<.5 and abs(x+.8)<1.6): continue
        put.append((x,y)); bug(x,y,random.uniform(-.9,.9)+random.choice((0,math.pi)),random.uniform(.3,.4),random.uniform(.095,.115),('crimson','white','gold')[len(put)%3],len(put)%2==0)
    for i in range(60): 
        x,y=random.uniform(-7,7),random.uniform(-4,8)
        if any(math.hypot(x-p,y-q)<.55 for p,q in put): continue
        ball((x,y,H(x,y)+.01),random.uniform(.03,.13),'mars',(1,1.2,.7))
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
def lathe(prof,p,mat,K=64,sub=0):
    """solid of revolution; prof is (radius,height) pairs"""
    prof=np.array(prof,float)
    o=mesh([(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in np.linspace(0,2*np.pi,K,endpoint=False)],[(i*K+q,i*K+(q+1)%K,(i+1)*K+(q+1)%K,(i+1)*K+q) for i in range(len(prof)-1) for q in range(K)],mat)
    o.location=p; return o
def boxes(items,mat,bev=.04):
    """many bevelled boxes in one mesh: (centre,size) or (centre,size,z-rotation)"""
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=2,affect='EDGES'); vv=np.array([v.co[:] for v in b.verts]); ff=[[v.index for v in f.verts] for f in b.faces]; b.free()
    vs=[];fs=[]
    for it in items:
        c,sz=V(*it[0]),V(*it[1]); a=it[2] if len(it)>2 else 0; n=len(vs)
        q=np.sign(vv)*(sz/2-bev)+(vv-np.sign(vv)*(.5-bev)); ca,sa=math.cos(a),math.sin(a)
        vs+=list(np.c_[q[:,0]*ca-q[:,1]*sa,q[:,0]*sa+q[:,1]*ca,q[:,2]]+c); fs+=[[n+k for k in f] for f in ff]
    return mesh(vs,fs,mat,False)
def spot(loc,tgt,e,deg,blend=.25,r=.15,col=(1,.95,.86)):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.spot_size=math.radians(deg); l.spot_blend=blend; l.shadow_soft_size=r; l.color=col
    o=link(bpy.data.objects.new('sp',l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def bump(mat,scale,strength,dist,detail=4):
    nt=M[mat].node_tree;n=nt.nodes; no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=detail; tc=n.new('ShaderNodeTexCoord');bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=strength;bu.inputs['Distance'].default_value=dist
    nt.links.new(tc.outputs['Object'],no.inputs['Vector']);nt.links.new(no.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],n['Principled BSDF'].inputs['Normal'])
def dance():
    setup(*C_,(0,-10.6,4.3),(0,0,1.0),lens=52,key=.22,fs=2.2,focus=10.6)
    P('stage',(.06,.034,.024),0,.6,Specular_IOR_Level=.3); P('felt',(.011,.0105,.012),0,.8,Sheen_Weight=.10,Sheen_Roughness=.35,Specular_IOR_Level=.22); P('satin',(.5,.006,.025),0,.3,coat=.3); P('cloth',(.85,.85,.86),0,.5); P('seq',(.92,.92,.94),.55,.2,coat=.4)
    bump('felt',110,.16,.008); bump('stage',7,.12,.03)
    off=[random.uniform(-3,3) for _ in range(34)]; boxes([((off[j]+k*14,j*.62-5,-.1),(13.98,.605,.2)) for j in range(34) for k in(-2,-1,0,1,2)],'stage',.012)
    # fedora, front towards +x in its own frame
    K=180; th=np.linspace(0,2*np.pi,K,endpoint=False); wrap=np.arctan2(np.sin(th),np.cos(th)); H0=1.12
    base=np.c_[1.0*np.cos(th),.8*np.sin(th)]
    def ring(k,z): return [tuple(q) for q in np.c_[base*np.reshape(k,(-1,1)),np.broadcast_to(z,(K,))]]
    pinch=np.exp(-((np.abs(wrap)-.62)/.3)**2); R=[]
    for r in np.linspace(1.78,1.03,26):
        q=(r-1.03)/.75; R.append(ring(r,.05+.30*q**2.2*np.sin(th)**2-.17*q**1.5*np.exp(-(wrap/.75)**2)+.13*q**2*np.exp(-((np.abs(wrap)-np.pi)/.7)**2)))
    for sv in np.linspace(0,1,36):
        top=H0*(1+.05*np.cos(th)); k=1-.17*sv-.27*sv**1.5*pinch-.09*np.clip((sv-.86)/.14,0,1)**2; R.append(ring(k,.05+top*sv)); last=(k,.05+top)
    for q in np.linspace(.97,.0,30):
        xy=base*last[0][:,None]*q; dome=.05*(1-q**2); cr=.34*np.exp(-(xy[:,1]/.17)**2)*np.clip((1-q)/.28,0,1)**1.3*np.clip((xy[:,0]+.75)/.5,0,1)
        R.append([tuple(v) for v in np.c_[xy,(last[1]*q+(H0+.05)*(1-q))+dome-cr]])
    hat=bpy.data.objects.new('hat',None); link(hat); n=len(R); f=[(i*K+j,(i+1)*K+j,(i+1)*K+(j+1)%K,i*K+(j+1)%K) for i in range(n-1) for j in range(K)]
    o=mesh([v for r in R for v in r],f,'felt'); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.045; o.parent=hat
    edge=tube([v for v in R[0]],.034,'felt',True); edge.parent=hat
    prof=[(1.0,.0),(1.075,.02),(1.07,.27),(1.0,.29)]; vs=[]
    for rr,z in prof:
        sv=max(z,0)/H0; k=(rr-.17*sv-.27*sv**1.5*pinch); vs+=ring(k,.06+z)
    b=mesh(vs,[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(3) for j in range(K)],'satin'); b.parent=hat
    # flat bow on the wearer's side of the band
    y=-.885
    for s in(-1,1):
        w=[]; F=[]
        for i in range(13):
            u=i/12; hh=.085+.075*math.sin(u*1.75); 
            for j in range(9): vq=-1+j/4; w.append((.05+s*.27*u,y+.02-.055*math.sin(math.pi*u)**.7+.02*u*u-.012*math.cos(vq*5),.21+hh*vq))
        F=[(i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j) for i in range(12) for j in range(8)]; q=mesh(w,F,'satin'); q.modifiers.new('s','SOLIDIFY').thickness=.03; q.parent=hat
    kn=ball((.05,y-.035,.21),1,'satin',(.055,.035,.105)); kn.parent=hat
    hat.location=(-1.35,.1,.17); hat.rotation_euler=(.0,.0,-.8); hat.scale=(1.12,)*3
    # glove: capsules fused into one skin, then covered with sequin discs
    b=bmesh.new()
    def el(p,r,sc=(1,1,1),rot=0):
        from mathutils import Matrix
        bmesh.ops.create_uvsphere(b,u_segments=24,v_segments=16,radius=1,matrix=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Y')@Matrix.Diagonal((r*sc[0],r*sc[1],r*sc[2],1)))
    def limb(P0,rs):
        for (a,b1),(ra,rb) in zip(zip(P0,P0[1:]),zip(rs,rs[1:])):
            for t in np.linspace(0,1,14): el(tuple(V(*a)*(1-t)+V(*b1)*t),ra*(1-t)+rb*t,(1,.92,1))
    limb([(0,0,.12),(0,0,.45),(0,0,.75)],[.33,.27,.31]); el((0,0,1.02),.43,(1,.5,1.05)); el((-.05,-.03,.95),.36,(1,.6,1))
    limb([(-.31,0,1.2),(-.42,-.05,1.62),(-.47,-.03,1.98)],[.125,.115,.095]); limb([(-.11,0,1.3),(-.13,-.04,1.8),(-.14,0,2.24)],[.13,.12,.098])
    limb([(.1,0,1.3),(.15,-.03,1.76),(.19,0,2.14)],[.128,.117,.095]); limb([(.29,0,1.18),(.42,-.02,1.52),(.52,0,1.82)],[.115,.102,.082]); limb([(-.24,-.05,.78),(-.55,-.12,1.02),(-.80,-.16,1.32)],[.17,.14,.105])
    me=bpy.data.meshes.new('g'); b.to_mesh(me); b.free(); g=link(bpy.data.objects.new('g',me)); r=g.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.028; sm=g.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=7
    m2=bpy.data.meshes.new_from_object(g.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(g)
    m2.materials.append(M['cloth']); 
    for q in m2.polygons: q.use_smooth=True
    gl=link(bpy.data.objects.new('glove',m2)); C=np.zeros(len(m2.polygons)*3);N=C.copy(); m2.polygons.foreach_get('center',C);m2.polygons.foreach_get('normal',N);C=C.reshape(-1,3);N=N.reshape(-1,3)
    rng=np.random.RandomState(2); idx=rng.permutation(len(C)); cell={}; d=.043; vs=[];fs=[]
    for i in idx:
        c=C[i]; key=tuple((c//d).astype(int)); ok=True
        for a in(-1,0,1):
            for e in(-1,0,1):
                for h in(-1,0,1):
                    for q in cell.get((key[0]+a,key[1]+e,key[2]+h),()):
                        if np.sum((q-c)**2)<d*d: ok=False
        if not ok: continue
        cell.setdefault(key,[]).append(c); nn=nrm(N[i]+rng.normal(0,.13,3)+V(0,0,.12)); _,u,w=frame(nn); n0=len(vs); 
        for k in range(10): a=k*math.pi/5; vs.append(c+N[i]*.011+.027*(math.cos(a)*u+math.sin(a)*w))
        fs.append(tuple(range(n0,n0+10)))
    sq=mesh(vs,fs,'seq',False); hem=tube([(.36*math.cos(a),.33*math.sin(a),0) for a in np.linspace(0,2*np.pi,60,endpoint=False)],.045,'gold',True)
    for q in(gl,sq,hem): q.location=(1.75,-.35,.045); q.rotation_euler=(0,0,.22); q.scale=(1.13,)*3
    spot((-.6,-2.4,9.5),(.15,.0,0),4200,33,.12,.1); area((1,6,4.5),(0,0,.8),200,2.2,(1,.9,.75)); area((-6,2.5,2.2),(-1.2,0,.9),160,1.5,(1,.35,.3))
    # soft visible beam
    m=P('beam',(0,0,0)); nt=m.node_tree;n=nt.nodes; t=n.new('ShaderNodeBsdfTransparent');em=n.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.9,.72,1);ad=n.new('ShaderNodeAddShader');lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;mt=n.new('ShaderNodeMath');mt.operation='SUBTRACT';mt.inputs[0].default_value=1;pw=n.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.5;ge=n.new('ShaderNodeNewGeometry');sx=n.new('ShaderNodeSeparateXYZ');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.2;mr.inputs[2].default_value=5;mr.inputs[3].default_value=0;mr.inputs[4].default_value=.045;mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';L=nt.links.new
    L(lw.outputs['Facing'],mt.inputs[1]);L(mt.outputs[0],pw.inputs[0]);L(ge.outputs['Position'],sx.inputs[0]);L(sx.outputs[2],mr.inputs[0]);L(pw.outputs[0],mu.inputs[0]);L(mr.outputs[0],mu.inputs[1]);L(mu.outputs[0],em.inputs[1]);L(t.outputs[0],ad.inputs[0]);L(em.outputs[0],ad.inputs[1]);L(ad.outputs[0],n['Material Output'].inputs[0])
    top=V(-.6,2.0,9.5); bt=V(.15,2.0,0); KK=96; a=np.linspace(0,2*np.pi,KK,endpoint=False); vs=[tuple(top+V(.12*math.cos(x),.12*math.sin(x),0)) for x in a]+[tuple(bt+V(2.9*math.cos(x),1.2*math.sin(x),0)) for x in a]
    c=mesh(vs,[(j,(j+1)%KK,KK+(j+1)%KK,KK+j) for j in range(KK)],'beam'); c.visible_shadow=c.visible_diffuse=c.visible_glossy=False
def chess():
    setup(*C_,(1.2,-9.5,3.9),(.15,.1,.80),lens=61,key=.75,fs=.9,focus=9.75)
    P('sqd',(.012,.011,.012),0,.42,Specular_IOR_Level=.22); P('sql',(.13,.045,.03),0,.42,Specular_IOR_Level=.22); P('leather',(.42,.006,.018),0,.34,coat=.35); P('leather2',(.3,.004,.012),0,.4,coat=.2); bump('leather',38,.22,.02); P('jet',(.03,.028,.03),0,.22,coat=.3)
    for m,w in(('sqd',0),('sql',1)): boxes([((i,j,-.1),(.985,.985,.2)) for i in range(-4,4) for j in range(-3,5) if (i+j)%2==w],m,.015)
    boxes([((-.5,.5,-.16),(8.5,8.5,.2))],'gold',.04); P('table',(.012,.01,.01),0,.8,Specular_IOR_Level=.2); boxes([((-.5,.5,-.32),(60,60,.1))],'table',.01)
    base=lambda r:[(0,0),(r*.97,0),(r,.03),(r,.1),(r*.95,.135),(r*.86,.15),(r*.86,.18),(r*.92,.2),(r*.92,.235),(r*.8,.27),(r*.66,.33)]
    def sm(p,k=6):  # soften the profile without losing the collars
        p=np.array(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; t=np.linspace(0,s[-1],260); q=np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])]
        w=np.ones(k)/k
        for c in(0,1): e=np.pad(q[:,c],(k,k),'edge'); q[:,c]=np.convolve(e,w,'same')[k:-k]
        return np.maximum(q,0)
    collar=lambda r,z:[(r*.62,z-.03),(r,z),(r,z+.035),(r*.62,z+.065)]
    def king(p,m):
        lathe(sm(base(.36)+[(.17,.55),(.135,.85),(.14,1.0)]+collar(.24,1.05)+collar(.19,1.15)+[(.14,1.23),(.22,1.5),(.235,1.55),(.21,1.585),(.12,1.64),(.05,1.67),(0,1.68)]),p,m)
        boxes([(V(*p)+V(0,0,1.80),(.075,.07,.27)),(V(*p)+V(0,0,1.82),(.21,.06,.075))],m,.012)
    def queen(p,m):
        lathe(sm(base(.35)+[(.16,.52),(.125,.8),(.13,.95)]+collar(.225,1.0)+collar(.175,1.09)+[(.13,1.16),(.2,1.38),(.235,1.47),(.2,1.475),(.15,1.44),(.12,1.47),(.05,1.52),(0,1.53)],4),p,m)
        for a in np.linspace(0,2*np.pi,9,endpoint=False): ball(V(*p)+V(.212*math.cos(a),.212*math.sin(a),1.475),.042,m)
        ball(V(*p)+V(0,0,1.56),.065,m)
    def bishop(p,m):
        o=lathe(sm(base(.32)+[(.14,.48),(.105,.72),(.11,.84)]+collar(.2,.88)+[(.1,.98),(.165,1.08),(.17,1.15),(.12,1.27),(.05,1.35),(0,1.36)],5),p,m); ball(V(*p)+V(0,0,1.385),.048,m)
        b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces[:]); b.to_mesh(o.data); b.free()
        # cut the mitre slot
        c=boxes([((0,0,0),(.034,.6,.24))],m,.002); c.location=V(*p)+V(.12,0,1.25); c.rotation_euler=(0,.62,0); c.hide_render=True; q=o.modifiers.new('b','BOOLEAN'); q.operation='DIFFERENCE'; q.object=c; q.solver='EXACT'
    def pawn(p,m): lathe(sm(base(.29)+[(.125,.42),(.09,.6)]+collar(.175,.63)+[(.09,.71)],5),p,m); ball(V(*p)+V(0,0,.83),.155,m)
    def rook(p,m):
        lathe(sm(base(.33)+[(.19,.5),(.175,.75)]+collar(.25,.8)+[(.24,.88),(.255,1.0),(.255,1.02),(.17,1.02),(.17,.95),(0,.95)],3),p,m)
        for a in np.linspace(0,2*np.pi,6,endpoint=False): o=boxes([((0,0,0),(.085,.17,.13))],m,.01); o.location=V(*p)+V(.212*math.cos(a),.212*math.sin(a),1.075); o.rotation_euler=(0,0,a)
    king((-1,0,0),'gold'); queen((-2,1,0),'jet'); bishop((0,1,0),'ivory'); pawn((-2,-1,0),'ivory'); rook((2,1,0),'jet'); pawn((0,3,0),'gold'); pawn((-3,2,0),'gold'); king((1,3,0),'ivory'); bishop((3,3,0),'gold'); rook((-3,4,0),'ivory')
    # cricket ball at true scale against the pieces, seam in its local xy plane
    r=.655; root=link(bpy.data.objects.new('ball',None)); obs=[]
    o=ball((0,0,0),r,'leather'); obs.append(o); t=np.linspace(0,2*np.pi,240,endpoint=False)
    obs.append(sweep([(1.0*(r+.001)*math.cos(a),(r+.001)*math.sin(a),0) for a in np.linspace(0,2*np.pi+.01,200)],V(0,0,1),.085,.012,'leather2')); 
    obs.append(tube([(r*1.017*math.cos(a),r*1.017*math.sin(a),0) for a in t],.006,'jet',True,res=2))
    for z in(-.064,-.036,.036,.064):
        q=math.sqrt((r+.012)**2-z*z)+.002
        for k in range(84):
            a=(k+(.5 if abs(z)<.05 else 0))*2*np.pi/84; da=.030; dz=.007*(1 if z>0 else -1); obs.append(tube([(q*math.cos(a+s*da),q*math.sin(a+s*da),z+s*dz) for s in(-1,-.6,0,.6,1)],.0085,'gold',radii=[.5,.95,1.05,.95,.5],res=2))
    for o in obs:o.parent=root
    root.location=(1.02,-.72,r); root.rotation_mode='QUATERNION'; vw=nrm((.1,-.93,.36)); up=nrm(np.cross((1,0,0),vw))*-1; up=up*np.sign(up[2]); root.rotation_quaternion=Vector(.42*vw+.9*(math.cos(.45)*V(1,0,0)-math.sin(.45)*up)).to_track_quat('Z','Y')
    area((-3.5,6,4.5),(0,0,.8),130,2,(1,.85,.65))
def games():
    setup(*C_,(9.5,-15.5,11.2),(-.3,0,1.75),lens=36,key=1.15,fs=2.0,scale=1.6)
    P('turf',(.10,.20,.055),0,.75); P('turf2',(.13,.235,.065),0,.75); P('soil',(.16,.07,.035),0,.85); P('rock',(.13,.125,.125),0,.6); P('snow',(.75,.74,.72),0,.5); P('sand',(.5,.34,.14),0,.8)
    P('leaf',(.055,.15,.05),0,.7); P('leaf2',(.40,.012,.025),0,.6); P('wood',(.12,.055,.03),0,.7); P('sea',(.012,.075,.09),0,.1,coat=.6); P('foam',(.35,.45,.46),0,.35); P('lamp',(1,.75,.3),0,.3,3,(1,.62,.2)); P('steel',(.55,.56,.58),1,.28); P('base',(.02,.019,.02),0,.3,coat=.4)
    from mathutils import noise
    N=7; rad=lambda x,y:max(abs(x),abs(y))*.55+.45*math.hypot(x,y)+2.6*noise.noise(Vector((x*.27,y*.27,7)))
    W=8; land={}
    a0,b0=5,4  # track rectangle half extents
    trk=lambda x,y:(abs(x)==a0 and abs(y)<=b0) or (abs(y)==b0 and abs(x)<=a0)
    for x in range(-W,W+1):
        for y in range(-W+1,W):
            q=rad(x,y); near=min(abs(abs(x)-a0) if abs(y)<=b0+1 else 9,abs(abs(y)-b0) if abs(x)<=a0+1 else 9)
            if near<=1 and abs(x)<=a0+1 and abs(y)<=b0+1: land[x,y]=1
            elif q<7.0 or (abs(x)<=a0 and abs(y)<=b0): land[x,y]=1
    # hill at the back left; the track runs through it
    for (x,y) in list(land):
        d=math.hypot(x+2.9,(y-3.6)*1.05); h=4.9*max(0,1-(d/4.6)**1.5)+.5*noise.noise(Vector((x*.8,y*.8,2)))
        if h>1.0: land[x,y]=1+int(round(h))
    tops={k:[] for k in('turf','turf2','rock','snow','sand')}; soil=[];rock=[]
    tun=lambda x,y:trk(x,y) and land[x,y]>1
    for (x,y),h in land.items():
        edge=any((x+i,y+j) not in land for i,j in((1,0),(-1,0),(0,1),(0,-1)))
        lo=0
        for z in range(0,h):
            if trk(x,y) and z in(1,2) : continue
            c=((x,y,z+.5),(1,1,1))
            if z==h-1:
                k='snow' if h>=5 else 'rock' if h>=4 else ('sand' if edge and h==1 and not trk(x,y) else random.choice(('turf','turf2'))); 
                if k in('turf','turf2'): soil.append(((x,y,z+.36),(1,1,.72))); tops[k].append(((x,y,z+.86),(1.02,1.02,.3)))
                else: tops[k].append(c)
            else: (rock if z>=2 or random.random()<.25 else soil).append(c)
    for k,v in tops.items():
        if v: boxes(v,k,.045)
    boxes(soil,'soil',.045); boxes(rock,'rock',.045)
    S=11.5; sea=[];foam=[]
    for x in range(-9,10):
        for y in range(-8,9):
            if (x,y) not in land:
                nb=any((x+i,y+j) in land for i in(-1,0,1) for j in(-1,0,1)); (foam if nb and random.random()<.35 else sea).append(((x,y,.22+random.uniform(-.05,.05)),(1,1,.6)))
    boxes(sea,'sea',.03); boxes(foam,'foam',.03); boxes([((0,0,-.35),(19.6,17.6,.6))],'base',.08); P('table',(.012,.01,.01),0,.8,Specular_IOR_Level=.2); boxes([((0,0,-.7),(160,160,.1))],'table',.01)
    # track: sleepers and two rails with square corners filled by a curve
    sl=[];zt=1.0
    pts=[]; rr=1.2
    for cx,cy,a1 in((a0-rr,b0-rr,0),(-a0+rr,b0-rr,90),(-a0+rr,-b0+rr,180),(a0-rr,-b0+rr,270)):
        for a in np.linspace(a1,a1+90,14): pts.append((cx+rr*math.cos(math.radians(a)),cy+rr*math.sin(math.radians(a))))
    pts=np.array(pts+[pts[0]]); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; Lr=seg[-1]
    def at(s): s%=Lr; return V(np.interp(s,seg,pts[:,0]),np.interp(s,seg,pts[:,1]))
    def hd(s): d=at(s+.05)-at(s-.05); return math.atan2(d[1],d[0])
    ns=int(Lr/.42)
    for i in range(ns): s=i*Lr/ns; p=at(s); sl.append(((p[0],p[1],zt+.05),(.2,.86,.1),hd(s)))
    boxes(sl,'wood',.015)
    for sd in(-.27,.27):
        ln=[]
        for s in np.linspace(0,Lr,240,endpoint=False): p=at(s);a=hd(s); ln.append((p[0]-sd*math.sin(a),p[1]+sd*math.cos(a),zt+.13))
        tube(ln,.045,'steel',True,res=2)
    # train on the front straight, heading right (direction of increasing arc length)
    s0=min(np.linspace(0,Lr,900),key=lambda s:np.linalg.norm(at(s)-V(3.0,-b0)))
    def car(s,parts):
        p=at(s);a=hd(s);ca,sa=math.cos(a),math.sin(a); by={}
        for m,c,z in parts: by.setdefault(m,[]).append(((p[0]+c[0]*ca-c[1]*sa,p[1]+c[0]*sa+c[1]*ca,zt+.17+c[2]),z,a))
        for m,v in by.items(): boxes(v,m,.03)
        for u in(-.42,.0,.42):
            for v in(-.33,.33): q=lathe([(0,-.04),(.15,-.04),(.17,-.02),(.17,.02),(.15,.04),(0,.04)],(p[0]+u*ca-v*sa,p[1]+u*sa+v*ca,zt+.33),'gold',28); q.rotation_euler=(math.pi/2,0,a)
    car(s0,[('base',(0,0,.22),(1.5,.6,.14)),('crimson',(.22,0,.56),(1.0,.56,.56)),('crimson',(-.45,0,.75),(.52,.74,.95)),('lamp',(-.45,-.36,.93),(.28,.07,.3)),('lamp',(-.45,.36,.93),(.28,.07,.3)),('base',(-.45,0,1.27),(.66,.86,.1)),('gold',(.5,0,1.0),(.2,.2,.4)),('gold',(.5,0,1.22),(.3,.3,.1)),('gold',(.1,0,.9),(.2,.2,.18)),('lamp',(.75,0,.62),(.08,.2,.2)),('gold',(.78,0,.24),(.14,.66,.16))])
    for k,m in((1,'gold'),(2,'snow')): car(s0-1.72*k,[('base',(0,0,.22),(1.4,.6,.14)),('base',(.8,0,.22),(.35,.12,.08)),('crimson' if m=='snow' else 'wood',(0,0,.47),(1.36,.74,.4))]+([('gold',(random.uniform(-.5,.5),random.uniform(-.2,.2),.72+random.uniform(0,.08)),(.26,.26,.26)) for _ in range(16)] if m=='gold' else [('snow',(0,0,.86),(1.3,.7,.42)),('base',(0,0,1.12),(1.44,.84,.1))]+[('lamp',(u,v,.88),(.24,.05,.24)) for u in(-.4,0,.4) for v in(-.345,.345)]))
    boxes([((at(s0)[0]+u,-b0+v,zt+h),(q,q,q),t) for u,v,h,q,t in((.5,0,1.56,.17,.2),(.42,.04,1.72,.22,.6),(.28,-.03,1.92,.28,.1),(.12,.08,2.08,.24,.9),(.05,-.04,2.25,.36,.4),(-.18,.06,2.42,.3,.0),(-.3,0,2.62,.38,.7))],'snow',.03)
    # trees, cottage
    def tree(x,y,h,m):
        z=land[x,y]; boxes([((x,y,z+h/2),(.3,.3,h))],'wood',.03); it=[]
        for i in(-1,0,1):
            for j in(-1,0,1):
                for k in(0,1):
                    if (abs(i)+abs(j)==2 and (k==1 or random.random()<.4)): continue
                    it.append(((x+i*.52,y+j*.52,z+h+k*.52),(.52,.52,.52)))
        it.append(((x,y,z+h+1.04),(.52,.52,.52))); boxes(it,m,.04)
    for x,y,h,m in((3,2,1.1,'leaf'),(1,1,1.4,'leaf2'),(3,-1,1.2,'leaf'),(-3,-2,1.2,'leaf'),(3,0,1.0,'leaf2'),(3,6,1.1,'leaf'),(7,1,.9,'leaf'),(-7,-2,.9,'leaf') ):
        if (x,y) in land and land[x,y]==1: tree(x,y,h,m)
    hx,hy=-.6,-1.2; q=lambda x,y,z:(hx+x,hy+y,z)
    boxes([(q(0,0,1.6),(1.5,1.2,1.2))],'snow',.04)
    boxes([(q(0,0,2.25+.2*k),(1.8,1.5-.42*k,.22)) for k in range(4)],'crimson',.03); boxes([(q(0,-.61,1.45),(.34,.06,.8))],'wood',.02); boxes([(q(u,-.61,1.7),(.28,.06,.3)) for u in(-.46,.46)]+[(q(.76,0,1.7),(.06,.3,.3))],'lamp',.02)
def social():
    setup(1200,630,(0,-12,0),lens=45,key=.85,fs=.9,focus=11.0)
    ax=nrm((.42,-.1,1)); p0=V(2.35,0,.0)-ax*4.6; n=25; R=1.12; ax,u,v=frame(ax); rise=.385; st=.56
    f=lambda i,o:p0+ax*rise*i+R*(math.cos(i*st+o)*u+math.sin(i*st+o)*v)
    for o_ in(0,2.45):
        d=np.linspace(0,n-1,n*10); C=np.array([f(i,o_) for i in d]); W=np.tile(ax,(len(C),1)); sweep(C,W,.17,.06,'gold')
    for i in range(n):
        a,b=f(i,0),f(i,2.45); m=(a+b)/2; g=(b-a)*.02
        c1,c2=[('crimson','white'),('white','crimson'),('crimson','gold'),('gold','crimson')][random.randrange(4)]
        tube([a,m-g],.085,c1); tube([m+g,b],.085,c2)
    P('dust',(1,.7,.3),0,.3,1.6,(1,.6,.2))
    for _ in range(26):
        p=(random.uniform(-.5,7),random.uniform(2,6),random.uniform(-4,4)); ball(p,random.uniform(.015,.035),'dust')
ALL=dict(hobbies=hobbies,portfolio=portfolio,experience=experience,online=online,cv=cv,cosmobiome=cosmobiome,**{'dam-toolkit':dam,'quantum-folding':quantum,'folding-landscape':landscape,'grid-ecosystem':grid},lrrk2=lrrk2,**{'hobby-dance':dance,'hobby-chess-cricket':chess,'hobby-games':games,'social-preview':social})
if __name__=='__main__':
    import time,traceback,os
    mode=sys.argv[1]
    for k in sys.argv[2:] or ALL:
        t0=time.time()
        try:
            random.seed(4); np.random.seed(4); ALL[k](); s=bpy.context.scene
            if mode=='p': s.render.resolution_percentage=int(int(os.environ.get('PW',480))/s.render.resolution_x*100); s.cycles.samples=12
            else: s.cycles.samples=32; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.06
            s.render.filepath=f'{mode}_{k}.png'; bpy.ops.render.render(write_still=True); print('OK',k,round(time.time()-t0,1),flush=True)
        except Exception: traceback.print_exc()
