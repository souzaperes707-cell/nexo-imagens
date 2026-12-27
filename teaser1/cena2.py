"""Teaser 1, trecho 2 (9 a 27 s). python3 cena2.py largura amostras f0 f1 passo pasta"""
import sys,os;AQ=os.path.dirname(os.path.abspath(__file__))+'/'
W0,AM,F0,F1,PS,PA=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),os.path.abspath(sys.argv[6])
src=open(AQ+'cena1.py').read();a=src.index("src=open(AQ+");b=src.index("# ====",a);sys.argv=['x','x','x',str(W0),str(AM)];exec(src[a:b])
def rastro(P,w,m):
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=3;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for i,p in enumerate(P):s.points[i].co=(*p,1)
    c.bevel_factor_mapping_start=c.bevel_factor_mapping_end='SPLINE';o=bpy.data.objects.new('r',c);S.collection.objects.link(o);c.materials.append(m);return o
def olha(p,a,up):z=(p-a).normalized();x=up.cross(z).normalized();return mathutils.Matrix((x,z.cross(x),z)).transposed().to_quaternion()
def bez(P,n=80):
    O=[]
    for i in range(n+1):
        Q=[V(p) for p in P];t=i/n
        while len(Q)>1:Q=[a.lerp(b,t) for a,b in zip(Q,Q[1:])]
        O.append(Q[0])
    return O
OUM=mat((1,.5,.1),0,.3,(1,.40,.03),4.5);K_={};SET={}
LM=lambda l,al,s,p,c,sp=None:(luz(l,al,s,p,c,sp),S.collection.objects[-1])[1]
def rosto(nm,alt=5.6,y=1.7,zb=-1.15,dx=0,em=.10):
    m=bpy.data.materials.new('r');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(AQ+f'tx/s/{nm}_a000.webp');i.extension='CLIP';t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;t.links.new(i.outputs[1],b.inputs['Alpha']);o=plano((dx,y,zb+alt/2),(R(90),0,0),alt*1100/1310,alt,m);o.visible_shadow=False;return i,b
def fone(nm,l,rz,inc=0,cap=(.02,.021,.026)):
    g=bpy.data.objects.new('f',None);S.collection.objects.link(g);m,i=img(f'c_{nm}.jpg',.12,2.4,.6);L=[cx((0,0,.045),(.80,1.64,.09),mat(cap,0,.3,coat=.6),.045),plano((0,0,.0915),(0,0,0),.73,1.5,m)]
    for o in L:o.parent=g
    g.location=l;g.rotation_euler=(R(inc),0,R(rz));return i,m.node_tree.nodes['Principled BSDF'],g
def conj(nome,fz):
    fz();c=col(nome)
    for o in S.collection.objects:
        if o.parent is None:o.location+=V((3000*len(SET),0,0))
    guarda(c);SET[nome]=(c,V((3000*len(SET),0,0)))
def cabo(P,nm,w=.03):
    Q=bez(P);tubo(Q,w,mat((.75,.75,.73),0,.45),False);K_[nm+'r']=rastro([q+V((0,0,.012)) for q in Q],w*1.12,OUM)
TE_=(.45,.60,1);VERM=(1,.10,.05)
def base(nm,rz,l,inc=0):K_[nm+'t'],K_[nm+'e'],g=fone(nm,l,rz,inc);K_[nm+'l']=LM((l[0]*.6,l[1]+.75,.9),(0,1.7,2.4),1.0,0,TE_);return g
# ---- Helena: bancada do jornal
def helena():
    cx((0,-.6,-.1),(12,4.6,.2),mat((.03,.045,.09),0,.12,coat=1),.05);cx((0,-.6,.004),(12,.05,.01),mat((1,1,1),0,.3,(.3,.55,1),6),0);base('HELENA',-13,(-.42,-1.25,0));cabo([(-3.6,-2.6,.03),(-2.0,-2.6,.03),(-1.2,-3.0,.03),(-.75,-2.6,.03),(-.6,-2.02,.05)],'HELENA')
    m=img('tvp.jpg',.3,1.15)[0];plano((-.6,7.5,3.4),(R(90),0,0),13,8.1,m)
    X=mat((.72,.70,.66),0,.2,coat=.8);torno([(0,0),(.32,0),(.37,.06),(.41,.72),(.385,.72),(.34,.1),(0,.08)],X,(1.25,-.75,0));toro((1.68,-.75,.38),.2,.05,X,(R(90),0,0))
    for k in range(4):cx((.75-.03*k,-1.9+.02*k,.012+k*.012),(1.25,1.6,.01),mat((.62,.61,.58),0,.8),0,(0,0,R(9-3*k)))
    for i in range(11):cx((.72,-1.35-i*.105,.0565),(.8-(i*37%5)*.07,.028,.002),mat((.10,.10,.12),0,.8),0,(0,0,0))
    cil((1.9,.55,.55),.035,1.1,ACO());torno([(0,-.2),(.13,-.18),(.16,.05),(.15,.28),(0,.36)],mat((.03,.03,.035),0,.8,bump=(80,.8)),(1.9,.45,1.25),(R(-22),0,0))
    for x in(-3.4,3.5):cx((x,5.2,6.2),(1.6,.3,1.1),PRETO(),.05);plano((x,5.0,6.2),(R(78),0,0),1.4,.9,mat((1,1,1),0,.4,(.85,.92,1),16))
    LM((-3.4,-1.6,5.4),(0,1.7,2.4),1.6,330,(.80,.88,1));LM((3.6,.4,4.2),(0,1.7,2.4),1.0,190,(1,.80,.62));LM((0,5.5,5.8),(0,1.7,3),2.2,150,(.35,.55,1))
# ---- Nando: bancada da oficina
def nando():
    cx((0,-.6,-.1),(12,4.6,.2),mat((.15,.13,.11),.85,.45,bump=(16,.4,(1,6,1)),rr=(.25,.65)),.02);base('NANDO',14,(-.55,-1.2,0),0);cabo([(3.8,-2.2,.03),(2.4,-3.2,.03),(.9,-3.1,.03),(-.2,-2.8,.03),(-.36,-2.0,.05)],'NANDO');A=ACO();VR=mat((.42,.025,.018),.2,.32,coat=.7,bump=(60,.04))
    cx((2.2,1.2,.8),(1.9,1.4,1.6),VR,.06)
    for z in(.38,.86,1.3):cx((2.2,.49,z),(1.7,.03,.36),VR,.03);cx((2.2,.44,z+.06),(.9,.06,.05),A,.02)
    for x,y,a in((1.05,-1.35,24),(1.55,-1.7,-32)):cx((x,y,.05),(.17,1.5,.06),A,.02,(0,0,R(a)));toro((x-math.sin(R(a))*.82,y+math.cos(R(a))*.82,.05),.2,.065,A,esc=(1,1,.6))
    for x,y in((.75,-.45),(-1.6,-.65),(-1.35,-1.9),(1.0,-2.3)):cil((x,y,.06),.14,.12,A,(0,0,x),.014,6)
    plano((0,6.4,3.2),(R(90),0,0),16,9,mat((.20,.14,.10),0,.85,bump=(2,.6)));cx((-.4,6.1,3.9),(7.5,.1,3.2),mat((.24,.15,.08),0,.8,bump=(6,.2)),.02)
    for i in range(12):
        x=-3.7+i*.6;h=.8+(i*7%5)*.22
        if i%3:cx((x,5.95,4.7-h/2),(.11,.05,h),A,.02);toro((x,5.95,4.75),.15,.045,A,(R(90),0,0));toro((x,5.95,4.7-h),.13,.045,A,(R(90),0,0))
        else:cil((x,5.95,4.9),.09,.5,mat((.7,.12,.03),0,.3,coat=.5));cil((x,5.95,4.3),.03,.8,A)
    PN=mat((.015,.015,.016),0,.85,bump=(20,.5))
    for k in range(4):toro((-3.6,4.2,.35+k*.62),.95,.31,PN)
    L=esf((1.5,4.2,5.0),.17,mat((1,.7,.4),0,.4,(1,.58,.24),40));torno([(.1,.3),(.16,.26),(.62,-.08),(.64,-.1),(.6,-.08),(.12,.22)],mat((.03,.10,.07),.3,.4),(1.5,4.2,5.05));K_['Nlamp']=LM((1.5,3.6,4.9),(0,1.7,1.6),.4,260,(1,.62,.30));LM((-3.2,-1.2,4.6),(0,1.7,2),1.4,170,(1,.74,.48));LM((-4,3.5,3),(-1,5,3),1.5,120,(.35,.5,1))
# ---- Maira: mesa escura
def maira():
    cx((0,-.6,-.1),(12,4.6,.2),mat((.012,.013,.017),0,.35,bump=(110,.08)),.02);base('MAIRA',-10,(.88,-1.35,0));cabo([(-3.4,-2.9,.03),(-1.4,-3.4,.03),(.3,-3.3,.03),(.85,-2.9,.03),(.76,-2.14,.05)],'MAIRA')
    for i in range(9):
        for j in range(4):q=(i,j) in((3,1),(7,2));cx((-2.62+i*.34-.02*j,-1.75+j*.33,.10),(.29,.28,.14),mat((.02,.022,.028),0,.42,em=VERM if q else (.06,.42,.55),es=1.6 if q else .035),.045)
    cx((-1.27,-1.26,.02),(3.2,1.55,.06),PRETO(),.04)
    for s,x in((-1,-2.75),(1,2.75)):
        g=(R(90),0,R(-s*38));o=cx((x,1.0,2.2),(2.7,.12,1.75),PRETO(),.04,(0,0,R(-s*38)));m,i=img('s/cod_000.jpg',.2,1.5);n=V((s*math.sin(R(-38))*1,-math.cos(R(38)),0));plano((x+n.x*.075,1.0+n.y*.075,2.2),(R(90),0,R(-s*38)),2.5,1.56,m);K_[f'Mcod{s}']=i;cil((x+s*.1,1.15,.7),.07,1.4,PRETO());cil((x+s*.1,1.15,.03),.55,.05,PRETO())
    plano((0,6.2,3.2),(R(90),0,0),16,9,mat((.03,.032,.045),0,.8,bump=(3,.3)))
    for i in range(26):cx((-4.6+(i*53%92)*.1,5.6,.9+(i*31%47)*.11),(.05,.03,.03),mat((1,1,1),0,.4,[(.1,1,.4),(.15,.5,1),(1,.12,.05)][i%3],11),0)
    for x in(-3.1,-1.0,3.0):cx((x,5.9,3),(1.5,.7,6),mat((.02,.021,.026),.4,.4),.03)
    LM((-3.0,-.4,2.6),(0,1.7,2.6),1.3,62,(.30,.85,.90));LM((3.0,-.4,2.6),(0,1.7,2.6),1.3,70,(.35,.65,1));LM((1.6,4.4,5.2),(0,1.7,3.6),1.0,190,(.65,.25,1));LM((0,-3.5,4.5),(0,1.7,2.6),1.6,95,(.80,.85,1))
# ---- Rafael: balcao do bar
def rafael():
    cx((0,-.6,-.1),(12,4.6,.2),madeira((.06,.02,.008),(.26,.1,.035),(.12,.32)),.04);base('RAFAEL',11,(-.5,-1.35,0));cabo([(3.6,-2.9,.03),(1.8,-3.4,.03),(.2,-3.2,.03),(-.3,-2.9,.03),(-.36,-2.15,.05)],'RAFAEL')
    PR=madeira((.05,.02,.01),(.14,.06,.03));plano((0,6.6,3.4),(R(90),0,0),16,9,mat((.10,.035,.02),0,.8,bump=(3,.5)));G=[mat(c,0,.05,tr=.92) for c in((.05,.3,.08),(.45,.16,.02),(.75,.45,.1),(.6,.7,.7),(.35,.03,.02))];RT=[mat(c,0,.6) for c in((.7,.62,.45),(.5,.08,.05),(.08,.12,.25))]
    for z in(1.0,3.1,5.2):
        cx((0,5.8,z),(13,.9,.1),PR,.02)
        for i in range(17):x=-5.6+i*.7+random.uniform(-.08,.08);h=random.uniform(1.45,1.75);r=.21;torno([(0,0),(r,0),(r,h*.55),(r*.8,h*.66),(r*.32,h*.78),(r*.3,h),(0,h)],random.choice(G),(x,5.7,z+.05),n=36);torno([(r*1.01,h*.15),(r*1.01,h*.43)],random.choice(RT),(x,5.7,z+.05),n=36)
    c=(1.35,-.75,0);V1=mat((1,1,1),0,.01,tr=1,ior=1.45);torno([(0,0),(.40,0),(.43,.05),(.54,1.35),(.50,1.35),(.395,.15),(0,.13)],V1,c,n=12);torno([(0,.15),(.39,.155),(.475,1.0),(0,1.0)],mat((.95,.5,.08),0,.02,(1,.3,.02),.05,tr=.93,ior=1.33),c,n=48);torno([(0,.99),(.475,.99),(.49,1.2),(.3,1.24),(0,1.23)],mat((.95,.88,.74),0,.8,bump=(60,.7)),c,n=48)
    for x in(-2.9,.9,3.4):esf((x,3.6,5.3),.15,mat((1,.6,.25),0,.4,(1,.55,.2),45));LM((x,3.6,5.2),(x*.6,4.6,1.5),.25,110,QU)
    gotas(26,(-1.8,2.2),(-2.6,-.4));LM((-3.2,-1.0,4.8),(0,1.7,2.4),1.3,170,(1,.66,.36));LM((3.4,.6,4.0),(0,1.7,2.6),1.0,120,(.40,.55,1));LM((-.8,4.2,5.0),(0,1.7,3.6),.9,150,(1,.6,.3))
# ---- relogio da rua: segmentos de verdade
def relogio():
    cx((0,.35,0),(7.4,.6,3.0),mat((.02,.021,.025),.3,.4,bump=(40,.05)),.09);cx((0,.02,0),(6.9,.06,2.5),mat((.004,.004,.006),0,.25,coat=.7),.05);cx((0,1.6,4.4),(.5,.5,7),mat((.09,.09,.10),.6,.5),.03);cil((0,1.6,-5),.28,9,mat((.09,.09,.10),.6,.5))
    AP=mat((.05,.02,.012),0,.4);SG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'};PS_=dict(a=(0,.86,0),g=(0,0,0),d=(0,-.86,0),f=(-.47,.43,1),b=(.47,.43,1),e=(-.47,-.43,1),c=(.47,-.43,1));K_['seg']=[]
    for k,x in enumerate((-2.55,-1.15,1.15,2.55)):
        for n,(dx,dz,v) in PS_.items():
            m=mat((.05,.02,.012),0,.35,(1,.30,.05),.02);o=cx((x+dx,-.05,dz),(.15,.09,.70) if v else (.76,.09,.15),m,.055);K_['seg'].append((k,n,m))
    K_['SG']=SG;K_['dp']=[]
    for z in(.36,-.36):m=mat((.05,.02,.012),0,.35,(1,.30,.05),7);cx((0,-.05,z),(.2,.09,.2),m,.05);K_['dp'].append(m)
    gm=mat((1,1,1),0,.02,tr=1,ior=1.33)
    for _ in range(90):o=esf((random.uniform(-3.4,3.4),-.015,random.uniform(-1.2,1.2)),1,gm,14,10);r=random.choice([.012,.018,.03]);o.scale=(r,r*.5,r*random.uniform(1,1.6));o.visible_shadow=False
    for i in range(150):y=random.uniform(26,60);x=random.uniform(-26,26);esf((x,y,random.uniform(-9,11)),random.uniform(.22,.5),mat((1,1,1),0,.4,random.choice([(1,.62,.28),(1,.75,.45),(.5,.7,1),(1,.12,.06)]),random.uniform(5,14)),12,8)
    for i in range(11):
        m=img(f'fc_{i%8}.jpg',.8,1.6,0,0,f'fe_{i%8}.jpg')[0];h=[24,34,28,44,30,38,26,48,32,40,29][i];plano((-34+i*6.8,66+i%3*7,-13+h/2),(R(90),0,0),9.5,h,m)
    LM((-4,-4,4),(0,0,0),1.4,150,AZ);LM((4.5,-3,-1),(0,0,0),1,60,QU)
# ---- Claudio na TV
def claudio():
    cx((0,.2,-.1),(9,4.4,.2),madeira((.05,.022,.012),(.15,.07,.035)),0);plano((0,3.6,2),(R(90),0,0),14,9,mat((.03,.045,.06),0,.8,bump=(5,.2)));P=PRETO();cx((0,.35,1.0),(2.7,1.0,1.95),mat((.05,.045,.045),0,.4,bump=(70,.08)),.12);cx((-.22,-.16,1.02),(2.05,.1,1.62),P,.1)
    m,K_['TVi']=img('s/tvc_000.jpg',.08,2.4,1);plano((-.22,-.222,1.02),(R(90),0,0),1.86,1.42,m)
    for z in(1.45,1.12):cil((1.07,-.17,z),.12,.12,ACO(),(R(90),0,0),.02);cx((1.07,-.24,z+.05),(.02,.02,.09),P,.004)
    for i in range(9):cx((1.07,-.155,.35+i*.055),(.3,.02,.022),P,.004)
    for s in(-1,1):tubo([(0,.4,1.95),(s*.45,.45,2.6),(s*.95,.5,3.3)],.012,ACO(),False)
    X=mat((.75,.72,.66),0,.2,coat=.8);torno([(0,0),(.2,0),(.24,.05),(.27,.42),(.25,.42),(.22,.08),(0,.06)],X,(.95,-1.0,0));toro((1.23,-1.0,.22),.12,.03,X,(R(90),0,0));LM((-3,-2.5,3),(0,0,.8),1.4,45,AZ);LM((3,-1.4,2.6),(.8,-.6,.3),.5,26,QU);K_['TVl']=LM((-.2,-1.0,1.0),(-.2,-3,.0),1.2,16,(.5,.65,1))
for n,f in(('HELENA',helena),('NANDO',nando),('MAIRA',maira),('RAFAEL',rafael),('REL',relogio),('CLA',claudio)):
    if n in('HELENA','NANDO','MAIRA','RAFAEL'):
        def g(n=n,f=f):f();K_[n+'i'],K_[n+'b']=rosto(n,**dict(HELENA=dict(alt=4.4,zb=-.55),NANDO=dict(alt=5.0,zb=-.45,dx=.1),MAIRA=dict(alt=4.8,zb=-.40,dx=-.1),RAFAEL=dict(alt=4.9,zb=-.45))[n])
        conj(n,g)
    else:conj(n,f)
# ================= tempo
CENAS=[('HELENA','a',216,271),('NANDO','a',271,324),('MAIRA','a',324,374),('RAFAEL','a',374,427),('REL','',427,472),('HELENA','z',472,487),('NANDO','z',487,502),('MAIRA','z',502,517),('RAFAEL','z',517,532),('CLA','',532,648)]
c=bpy.data.cameras.new('c');K=bpy.data.objects.new('c',c);S.collection.objects.link(K);S.camera=K;K.rotation_mode='QUATERNION';c.dof.use_dof=True;c.clip_start=.01;c.clip_end=400
ROT=dict(HELENA=1,NANDO=-1,MAIRA=1,RAFAEL=-1)
def camera(n,md,t,d):   # t segundos na cena, d duracao
    u=t/d
    if n in ROT:
        s=ROT[n];l=K_[n+'pos']
        if md=='a':
            k=ss(t/1.15);p=V((l.x-s*.7,l.y-2.05,.62)).lerp(V((s*.42,-5.75,2.65)),k);a=V((l.x,l.y+.1,.25)).lerp(V((0,1.2,1.42)),k);p+=V((-s*.5*max(0,u-.45),.75*max(0,u-.45),.12*max(0,u-.45)));f=(l-p).length;f=mx(f,(V((0,1.7,2.5))-p).length,ss((t-.75)/.45));g=ss((u-.90)/.10)
            p=p.lerp(V((l.x,l.y-.25,.55)),g*.55);a=a.lerp(l,g*.8);return p,a,V((s*.10*(1-k),0,1)),38,f,mx(1.1,1.7,k)
        p=V((s*(.42-.3*u),-5.75+.40*u,2.65));return p,V((0,1.2,1.33)),V((s*.03,0,1)),42,(V((0,1.7,2.5))-p).length,1.3
    if n=='REL':
        k=ss(u*1.08);p=V((-2.6,-15.5,-3.0)).lerp(V((1.85,-6.6,-.15)),k);return p,V((0,0,.3)).lerp(V((1.85,0,0)),k),V((.10*(1-k),0,1)),mx(30,38,k),(V((mx(0,1.7,k),0,0))-p).length,.16
    k=ss(t/2.4);g=ss((t-3.1)/1.75);p=V((.95,-4.1,1.25)).lerp(V((.12,-3.3,1.1)),k).lerp(V((-.27,-1.30,1.17)),g);return p,V((-.05,-.1,1.05)).lerp(V((-.27,-.2,1.17)),g),V((mx(-.07,0,k),0,1)),36,(V((-.22,-.22,1.05))-p).length,1.4
for n in ROT:K_[n+'pos']=[o for o in SET[n][0].objects if o.type=='EMPTY'][-1].location-SET[n][1]
S.render.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.transmission_bounces=6;S.cycles.transparent_max_bounces=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=4;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.render.resolution_x,S.render.resolution_y=W0,W0*16//9;S.view_settings.view_transform='AgX';S.view_settings.exposure=.55;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97;mundo((.004,.006,.013))
for n,(cc,_) in SET.items():cc.hide_render=True
for f in ([int(x) for x in os.environ['LS'].split()] if 'LS' in os.environ else range(F0,F1,PS)):
    s=f'{PA}/{f:04d}.jpg'
    if os.path.exists(s):continue
    n,md,f0,f1=[q for q in CENAS if q[2]<=f<q[3]][0];cc,off=SET[n];d=(f1-f0)/24
    for q,(z,_) in SET.items():z.hide_render=q!=n
    for g in(f-1,f,f+1):
        t=(min(max(g,f0),f1)-f0)/24;p,a,up,le,fo,fs=camera(n,md,t,d);p=p+V((math.sin(g*.21),math.sin(g*.15+1),math.sin(g*.18+2)))*.012;K.location=p+off;K.rotation_quaternion=olha(p,a,up.normalized());c.lens=le
        for o,k in((K,'location'),(K,'rotation_quaternion'),(c,'lens')):o.keyframe_insert(k,frame=g)
    t=(f-f0)/24;p,a,up,le,fo,fs=camera(n,md,t,d)
    if n in ROT:
        j=min(f-f0,55 if md=='a' else 17);K_[n+'i'].image.filepath=AQ+f'tx/s/{n}_{md}{j:03d}.webp';K_[n+'i'].image.reload();r=K_[n+'r'].data;L=K_[n+'l'];e=K_[n+'e']
        if md=='a':
            q=ss(t/.55);r.bevel_factor_end=max(.001,q);r.bevel_factor_start=max(0,q-.42) if t<.55 else min(1,.58+(t-.55)*1.4);k=ss((t-.42)/.30);K_[n+'t'].image.filepath=AQ+f'tx/c_{n}.jpg';e.inputs['Emission Strength'].default_value=.05+2.35*k;L.data.energy=26*k+30*k*max(0,1-abs(t-.6)/.25);L.data.color=[mx(x,y,ss((t-.6)/.4)) for x,y in zip((1,.72,.34),TE_)]
        else:r.bevel_factor_end=r.bevel_factor_start=0;K_[n+'t'].image.filepath=AQ+f'tx/c_{n}_z{j:03d}.jpg';e.inputs['Emission Strength'].default_value=2.4;k=ss((t-.12)/.2);L.data.energy=mx(26,40 if n!='MAIRA' else 90,k);L.data.color=[mx(x,y,k) for x,y in zip(TE_,VERM)]
        K_[n+'t'].image.reload()
        if n=='MAIRA':
            for s_ in(-1,1):K_[f'Mcod{s_}'].image.filepath=AQ+f'tx/s/cod_{(min(j,55) if md=="a" else 55):03d}.jpg';K_[f'Mcod{s_}'].image.reload()
        if n=='NANDO':K_['Nlamp'].location.x=off.x+1.5+.35*math.sin(f*.13)
    elif n=='REL':
        v='2347' if f-f0>=27 else '2346'
        for k,sg,m in K_['seg']:b=m.node_tree.nodes['Principled BSDF'].inputs;on=sg in K_['SG'][v[k]];b['Emission Strength'].default_value=7 if on else .015;b['Emission Color'].default_value=(1,.05,.02,1) if v=='2347' else (1,.30,.05,1)
        for m in K_['dp']:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=7 if (f-f0)%24<14 or f-f0>=27 else .05;m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.05,.02,1) if v=='2347' else (1,.30,.05,1)
    else:
        q=AQ+f'tx/s/tvc_{min(115,f-f0):03d}.jpg'
        if os.path.exists(q):K_['TVi'].image.filepath=q;K_['TVi'].image.reload()
    S.frame_set(f);c.dof.focus_distance,c.dof.aperture_fstop,c.lens=fo,fs*(1 if n in('CLA','REL') else 1.6),le;S.render.filepath=s;bpy.ops.render.render(write_still=True)
