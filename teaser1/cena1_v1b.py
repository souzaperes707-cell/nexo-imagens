"""Teaser 1, trecho 1 (0-9 s): maquininha -> cabo -> cidade. python3 cena1.py largura amostras f0 f1 passo pasta"""
import sys,os;AQ=os.path.dirname(os.path.abspath(__file__))+'/'
W0,AM,F0,F1,PS,PA=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),os.path.abspath(sys.argv[6])
src=open(AQ+'base_cenas.py').read().split('def celular')[0];sys.argv=['x','x','x',str(W0),str(AM)];exec(src);exec(open(AQ+'rapido.py').read())
import numpy as np,pickle;os.makedirs(PA,exist_ok=True);random.seed(12);PXS=W0/1080
ss=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)));mx=lambda a,b,k:a+(b-a)*k;Z=V((0,0,1));OU=(1,.62,.16)
def col(n):c=bpy.data.collections.new(n);S.collection.children.link(c);return c
CA,CB,CC=col('A'),col('B'),col('C')
def guarda(c):
    for o in list(S.collection.objects):S.collection.objects.unlink(o);c.objects.link(o)
def img(p,rough=.5,em=0,coat=0,bump=0,emf=None):
    m=bpy.data.materials.new('i');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(AQ+'tx/'+p,check_existing=True);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat
    if emf:
        e=t.nodes.new('ShaderNodeTexImage');e.image=bpy.data.images.load(AQ+'tx/'+emf,check_existing=True);t.links.new(e.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;t.links.new(i.outputs[0],b.inputs['Base Color'])
        if bump:u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.15;t.links.new(i.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    elif em:b.inputs['Base Color'].default_value=(0,0,0,1);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    else:t.links.new(i.outputs[0],b.inputs['Base Color'])
    return m,i
def malha(v,f,m,liso=False,uv=None):
    d=bpy.data.meshes.new('m');d.from_pydata(v,[],f)
    if uv:
        u=d.uv_layers.new()
        for l in range(len(d.loops)):u.data[l].uv=uv[l]
    o=bpy.data.objects.new('m',d);S.collection.objects.link(o);return fim(o,m,liso)
# ================= A: balcao da padaria (1 unidade = 10 cm)
GR=mat((.045,.04,.038),0,.16,coat=.5);t=GR.node_tree;vo=t.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=9;tc=t.nodes.new('ShaderNodeTexCoord');cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.16,.12,.095,1);cr.color_ramp.elements[1].color=(.022,.02,.02,1);cr.color_ramp.elements[1].position=.34;t.links.new(tc.outputs['Object'],vo.inputs[0]);t.links.new(vo.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
cx((0,3,-.15),(40,14,.3),GR,.08)
POS=bpy.data.objects.new('pos',None);S.collection.objects.link(POS);PL=mat((.022,.024,.03),0,.36,coat=.25,bump=(160,.05));CZ=mat((.10,.105,.12),0,.42,bump=(200,.04));G=[cx((0,0,.17),(.92,1.95,.30),PL,.10),cx((0,.06,.325),(.86,1.78,.03),PL,.03)]
m,VI=img('pos_000.jpg',.22,2.0,0);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.12;v=[(-.37,.17,.343),(.37,.17,.343),(.37,.80,.343),(-.37,.80,.343)];o=malha(v,[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)]);G.append(o)
for j in range(4):
    for i in range(3):
        x,y=-.255+i*.255,.02-j*.17;G.append(cx((x,y,.36),(.2,.125,.05),CZ,.022));s='123456789*0#'[j*3+i];o=texto(s,(x,y,.387),(0,0,0),.085,mat((.8,.84,.9),0,.5,(.7,.8,1),.5),.001);G.append(o)
for i,(c,s) in enumerate((((.55,.02,.015),'X'),((.7,.42,.02),'<'),((.02,.36,.09),'O'))):x=-.255+i*.255;G+=[cx((x,-.69,.36),(.2,.13,.05),mat(c,0,.3,coat=.4),.022),texto(s,(x,-.69,.387),(0,0,0),.08,mat((1,1,1),0,.5),.001)]
LED=[]
for i in range(4):m=mat((.02,.05,.03),0,.3,(.15,1,.35),.02);LED.append(m);G.append(cx((-.2+i*.133,.875,.345),(.075,.028,.014),m,.005))
for o in G:o.parent=POS
POS.rotation_euler=(R(13),0,R(-9));POS.location=(0,0,.16)
# pao frances: casca, pestana, farinha
def pao(l,giro,s=1,inc=0):
    N,M=72,40;v=[];sd=random.random()*50;f=[]
    for i in range(N+1):
        a=i/N*2-1;x=a*.78;ra=.335*(max(0,1-abs(a)**2.6))**.52
        for j in range(M):
            b=2*math.pi*j/M;y,z=math.cos(b),math.sin(b);h=.92 if z>0 else .62;q=math.exp(-(y+.10+.05*math.sin(a*5))**2/.018)*(z>0)*max(0,1-abs(a)**4);r_=ra*(1+.02*mathutils.noise.noise((a*4+sd,y*3,z*3))+.10*math.exp(-(y-.16)**2/.02)*(z>0)-.20*q);v.append((x,y*r_,z*r_*h))
    for i in range(N):f+=[(i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j) for j in range(M)]
    o=malha(v,f,PAO,True);o.location=l;o.rotation_euler=(inc,random.uniform(-.1,.1),giro);o.scale=(s,s,s);return o
PAO=mat((.6,.28,.08),0,.48,coat=.22,bump=(34,.22));t=PAO.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=3.2;no.inputs['Detail'].default_value=7;sx=t.nodes.new('ShaderNodeSeparateXYZ');ad=t.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=1.0;cr=t.nodes.new('ShaderNodeValToRGB');E_=cr.color_ramp.elements;E_[0].position=.30;E_[0].color=(.78,.50,.22,1);E_[1].position=.92;E_[1].color=(.36,.11,.022,1);e=E_.new(.6);e.color=(.66,.30,.075,1);t.links.new(tc.outputs['Object'],no.inputs[0]);t.links.new(tc.outputs['Object'],sx.inputs[0]);t.links.new(sx.outputs[2],ad.inputs[0]);t.links.new(no.outputs[0],ad.inputs[2]);t.links.new(ad.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
VM_=mat((.33,.17,.065),0,.7,bump=(20,.6,(1,1,6)))
for k in range(9):toro((-1.75,2.35,.08+k*.075),1.12+k*.022,.043,VM_,esc=(1.15,.8,1))
for k in range(44):a=2*math.pi*k/44;cx((-1.75+1.33*math.cos(a)*1.0,2.35+.93*math.sin(a),.36),(.05,.05,.72),VM_,.015,(0,0,a))
for l,g,s in(((-2.3,2.1,.62),.3,1),((-1.55,1.95,.66),-.35,1.03),((-1.9,2.55,.70),.9,1),((-1.1,2.45,.62),1.7,.96),((-2.45,2.7,.66),1.3,.98),((-1.7,2.25,1.02),.15,1.02),((-1.25,2.75,.92),-.7,1),((-2.1,2.35,1.05),1.0,.97)):pao(l,g,s,random.uniform(-.2,.2))
pao((1.45,.95,.24),.55,1);pao((2.05,1.75,.24),-.4,.98)
PAP=mat((.56,.40,.23),0,.8,bump=(7,.7));cx((1.7,1.35,.012),(2.5,2.1,.02),PAP,.004,(0,0,.2))
# vitrine e prateleiras ao fundo, desfocadas
MA=madeira((.10,.045,.02),(.30,.14,.055));plano((0,9.2,3),(R(90),0,0),34,14,mat((.38,.20,.10),0,.6,bump=(2.5,.2)))
for z in(.9,2.7,4.5):
    cx((0,8.2,z),(16,1.6,.12),MA,.02);cx((0,7.45,z+.05),(16,.03,.03),mat((1,.7,.35),0,.5,(1,.62,.28),9),0)
    for i in range(17):
        if random.random()<.9:pao((-6.6+i*.82+random.uniform(-.1,.1),8.1+random.uniform(-.2,.2),z+.34),random.uniform(-.45,.45),1.0,0)
for x in(-3.4,.4,3.9):esf((x,6.2,4.9),.32,mat((1,.7,.35),0,.5,(1,.6,.27),22))
# mao com cartao
HA=bpy.data.objects.new('mao',None);S.collection.objects.link(HA);Y_,Fq=pickle.load(open(AQ+'maos.pkl','rb'))['pinca'];PE=mat((.42,.215,.13),0,.46,coat=.10,bump=(38,.22));b=PE.node_tree.nodes['Principled BSDF'].inputs;b['Subsurface Weight'].default_value=.22;b['Subsurface Radius'].default_value=(.10,.03,.015);b['Subsurface Scale'].default_value=.6
mo=malha([tuple(p) for p in Y_],[tuple(f) for f in Fq],PE,True);q=mo.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2;mo.parent=HA
TE=mat((.05,.075,.13),0,.9,bump=(120,.6,(1,5,1)));mg=torno([(.36,-.30),(.42,-.33),(.44,-.5),(.45,-1.2),(.50,-3.4)],TE,n=64);mg.rotation_euler=(R(-90),0,0);mg.scale=(1.05,.86,1);mg.parent=HA;mg.location=(-.02,-.02,0)
m,_=img('card.jpg',.22,0,.7);CT=cx((0,0,0),(.856,.54,.012),mat((.03,.13,.30),0,.25,coat=.6),.004);v=[(-.425,-.267,-.0068),(.425,-.267,-.0068),(.425,.267,-.0068),(-.425,.267,-.0068)];c2=malha([(a,b_,.0068) for a,b_,c_ in v],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)]);c2.parent=CT
luz((-3.2,-2.6,4.2),(0,.2,.3),1.5,95,(1,.74,.46));S.collection.objects[-1].visible_glossy=False;luz((3.4,1.6,3.4),(.1,.2,.3),1.1,130,(1,.80,.55));luz((.2,-4.5,1.6),(0,0,.4),1.4,26,(.45,.62,1));luz((0,5.8,5.2),(0,4,.4),3,260,(1,.66,.34));guarda(CA)
# ================= B: dentro do cabo
bpy.context.view_layer.update();MP=POS.matrix_world.copy();PV=MP@V((.0,.47,.343));NV=(MP.to_3x3()@Z).normalized()
TP=[PV+NV*.05,PV-NV*.5,PV-NV*1.4+V((0,.3,0)),V((.5,3.2,-2.6)),V((2.2,6.6,-3.1)),V((1.2,10.4,-2.4)),V((-1.8,13.6,-3.0)),V((-1.4,17.6,-2.4)),V((.4,21.5,-2.0)),V((.4,26,-2.0))]
def cat(P,n=60):
    Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];O=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n):u=k/n;O.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return O+[P[-1]]
class Cam_:
    def __init__(s,P):
        s.P=P;s.q=[0]
        for a,b in zip(P,P[1:]):s.q.append(s.q[-1]+(b-a).length)
        s.L=s.q[-1];s.a=np.array(s.q);s.X=np.array([tuple(p) for p in P])
    def __call__(s,u):u=max(0,min(s.L,u));return V([np.interp(u,s.a,s.X[:,k]) for k in range(3)])
    def eixo(s,u):
        t=(s(u+.05)-s(u-.05)).normalized();x=t.cross(Z).normalized();return t,x,x.cross(t)
TU=Cam_(cat(TP));RT=.42
def ao_longo(fun,u0,u1,n):return [fun(u0+(u1-u0)*i/n) for i in range(n+1)]
N,M=420,40;v=[];f=[]
for i in range(N+1):
    u=.42+(TU.L-.42)*i/N;p=TU(u);t_,x,y=TU.eixo(u);rr=RT*(1+.05*(math.sin(u*5.5)>.93))
    v+=[tuple(p+(x*math.cos(2*math.pi*j/M)+y*math.sin(2*math.pi*j/M))*rr) for j in range(M)]
for i in range(N):f+=[(i*M+j,(i+1)*M+j,(i+1)*M+(j+1)%M,i*M+(j+1)%M) for j in range(M)]
malha(v,f,mat((.012,.02,.045),.2,.24,coat=.6,bump=(9,.25)),True)
FI=[mat(c,0,.2,c,e) for c,e in(((.12,.34,1),1.3),((.3,.62,1),.8),((1,.6,.2),1.0),((.05,.14,.5),1.4))];CO_=mat((.75,.34,.12),1,.28)
for k in range(22):
    a0=random.random()*6.28;tw=random.uniform(-.16,.16);rr=RT*random.uniform(.80,.93);w=random.choice([.006,.009,.014]);tubo(ao_longo(lambda u:TU(u)+(TU.eixo(u)[1]*math.cos(a0+u*tw)+TU.eixo(u)[2]*math.sin(a0+u*tw))*rr,.45,TU.L,150),w,CO_ if k%4==0 else random.choice(FI),False)
for u in np.arange(1.2,TU.L-.5,1.9):
    t_,x,y=TU.eixo(u);o=toro(TU(u),RT*.985,.03,ACO());o.rotation_euler=t_.to_track_quat('Z','Y').to_euler();o=toro(TU(u+.09),RT*.97,.008,mat((.2,.5,1),0,.3,(.16,.42,1),7));o.rotation_euler=t_.to_track_quat('Z','Y').to_euler()
PU=[]
for k in range(90):
    m=[mat((1,.5,.1),0,.3,(1,.42,.06),6),mat((.4,.7,1),0,.3,(.2,.5,1),5)][k%3==0] if k<2 or k==3 else (PU[k%3 if k%3 else 3][0].data.materials[0] if len(PU)>3 else mat((1,.5,.1),0,.3,(1,.42,.06),6))
    o=esf((0,0,0),1,m,12,8);o.scale=(.005,.005,random.uniform(.05,.16));PU.append((o,random.random()*TU.L,random.random()*6.28,RT*random.uniform(.45,.86),random.uniform(1.5,6)))
guarda(CB)
# ================= C: Pionopolis (1 unidade = 1 m)
X0=V((1000,0,0));FA=[img(f'fc_{i}.jpg',.8,1.5,0,.25,f'fe_{i}.jpg')[0] for i in range(8)];TL=mat((.10,.095,.09),0,.9,bump=(1.5,.5));CX=mat((.06,.16,.34),0,.5);AC_=mat((.42,.42,.40),0,.6);FE=mat((.09,.09,.10),.6,.5)
def caixa(x0,x1,y0,y1,h,m,vz=0):
    esc=3.1;v=[];f=[];uv=[];of=random.randint(0,4)/5.;oz=random.randint(0,7)/8.
    for (ax,ay),(bx,by) in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        n=len(v);v+=[(ax,ay,vz),(bx,by,vz),(bx,by,h),(ax,ay,h)];f.append((n,n+1,n+2,n+3));w=max(1,round(math.hypot(bx-ax,by-ay)/3.4))/5.;k=max(1,round((h-vz)/esc))/8.;uv+=[(of,oz),(of+w,oz),(of+w,oz+k),(of,oz+k)]
    malha(v,f,m,uv=uv);malha([(x0,y0,h),(x1,y0,h),(x1,y1,h),(x0,y1,h)],[(0,1,2,3)],TL)
RUA=mat((.024,.025,.029),0,.3,bump=(2.6,.07),rr=(.03,.40));CAL=mat((.17,.165,.16),0,.6,bump=(3,.4),rr=(.25,.8));BR_=mat((.55,.55,.5),0,.6)
malha([(-400,-60,0),(400,-60,0),(400,900,0),(-400,900,0)],[(0,1,2,3)],RUA)
for s in(-1,1):
    for y in range(-60,420,60):cx((s*10.2,y+26,.09),(5.4,50,.18),CAL,.03)
for y in range(-50,420,8):cx((0,y,.012),(.16,3.6,.01),BR_,0)
for yq in range(-60,420,60):
    for k in range(12):cx((-6.9+k*1.25,yq+3.2,.012),(.62,3.2,.01),BR_,0)
PLA=[img(f'pl_{i}.jpg',.5,3.2)[0] for i in range(6)];VID=mat((.9,.7,.4),0,.3,(1,.68,.34),2.2);PORT=mat((.10,.11,.12),.5,.5,bump=(1.2,.8,(1,1,14)))
for s in(-1,1):
    for q in range(-60,420,60):
        y=q+2.
        while y<q+48:
            w=random.uniform(9,14);y1=min(q+51,y+w);h=random.choice([9.6,12.8,12.8,16,19.2,25.6 if q>60 else 16]);d=random.uniform(12,18);a,b_=sorted((s*13,s*(13+d)));caixa(a,b_,y,y1,h,random.choice(FA),3.4);cx(((a+b_)/2,(y+y1)/2,1.7),(b_-a,y1-y,3.4),mat((.12,.10,.09),0,.8),0)
            xf=s*12.97;n=max(1,int((y1-y)/4.2));ab=random.random()<.62
            for i in range(n):yy=y+(i+.5)*(y1-y)/n;cx((xf,yy,1.45),(.1,(y1-y)/n-.6,2.7),VID if ab and (i+int(y))%2==0 else PORT,0)
            if ab:o=plano((xf-s*.12,(y+y1)/2,3.05),(R(90),0,R(90) if s<0 else R(-90)),min(5.2,y1-y-1),1.1,random.choice(PLA));cx((xf-s*.7,(y+y1)/2,2.42),(1.3,y1-y-.6,.08),mat(random.choice([(.4,.05,.04),(.05,.2,.12),(.5,.35,.05)]),0,.7),.01)
            for _ in range(random.randint(2,6)):cx((s*12.75,random.uniform(y+1,y1-1),3.4+3.1*random.randint(0,max(0,int((h-6)/3.1)))+.75),(.5,.85,.55),AC_,.03)
            if random.random()<.75:cil(((a+b_)/2,(y+y1)/2,h+1.3),.95,1.7,CX,v=28);cx(((a+b_)/2,(y+y1)/2,h+.25),(2,2,.5),TL,0)
            for _ in range(3):p=V((random.uniform(a,b_),random.uniform(y,y1),h));tubo([p,p+V((0,0,random.uniform(1.6,3.4)))],.025,FE,False)
            y=y1+.05
# quarteiroes de tras e horizonte
FAR=[]
for i,(fc,fe) in enumerate(((0,1),(2,3),(5,6))):
    m,_=img(f'fc_{fc}.jpg',.9,1.25,0,0,f'fe_{fe}.jpg');FAR.append(m)
for _ in range(430):
    y=random.uniform(-40,760);x=random.choice([-1,1])*random.uniform(36,330);w=random.uniform(13,24);d=random.uniform(13,22);far=min(1,(abs(x)+max(0,y-150))/420);h=random.uniform(12,30)+random.random()**2.4*75*(.35+far);caixa(x-w/2,x+w/2,y-d/2,y+d/2,h,random.choice(FAR))
for _ in range(60):x=random.uniform(-260,260);y=random.uniform(470,860);h=random.uniform(30,120);caixa(x-9,x+9,y-9,y+9,h,random.choice(FAR))
# postes, transformadores, fiacao
FIO=mat((.012,.012,.014),0,.55);CON=mat((.30,.29,.27),0,.85,bump=(5,.4));LAM=mat((1,.75,.4),0,.5,(1,.62,.28),40);H=9.2;PY=list(range(-6,400,30));PX=-8.4
def fio(a,b,sag,w=.017,n=14):tubo([a.lerp(b,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)],w,FIO,False)
for s in(-1,1):
    x=s*8.4
    for i,y in enumerate(PY):
        cil((x,y,5.1),.15,10.2,CON,v=20);cx((x,y,9.05),(1.9,.12,.14),MA,.01);cx((x,y,7.4),(1.1,.1,.12),MA,.01)
        for k in(-.8,-.3,.3,.8):cil((x+k,y,9.24),.05,.22,mat((.5,.28,.15),0,.2,coat=1),v=14)
        if i%3==1:cil((x+.5,y-.1,8.1),.33,.95,AC_,v=24);[cil((x+.5+k,y-.1,8.72),.045,.3,mat((.4,.2,.12),0,.2),v=12) for k in(-.15,0,.15)]
        if i%2==0:tubo([V((x,y,8.6)),V((x-s*1.2,y,9.0)),V((x-s*2.4,y,8.95))],.05,FE);cx((x-s*2.7,y,8.88),(.9,.28,.12),FE,.03);cx((x-s*2.7,y,8.81),(.6,.2,.02),LAM,0)
        if i+1<len(PY):
            y2=PY[i+1]
            for k,g in((-.8,.55),(-.3,.48),(.3,.6),(.8,.52)):fio(V((x+k,y,9.36)),V((x+k,y2,9.36)),g)
            for _ in range(5):fio(V((x+random.uniform(-.15,.15),y,7.45-random.random()*.7)),V((x+random.uniform(-.15,.15),y2,7.45-random.random()*.7)),random.uniform(.5,1.2),random.choice([.013,.02,.03]))
        for _ in range(2):fio(V((x,y,7.3)),V((s*12.9,y+random.uniform(-9,9),random.uniform(4,8))),.3,.012,8)
        if i%2:fio(V((x,y,7.6)),V((-x,y+random.uniform(-2,2),7.6)),.7,.016)
# lampadas, carros
for i,y in enumerate(PY[:12]):
    for s in(-1,1):
        luz((s*5.7,y+(0 if s<0 else 13),8.6),(s*6.6,y+(0 if s<0 else 13),0),.3,9500,(1,.55,.22),150)
        for yy in(y,y+13):halo=esf((s*5.7,yy,8.72),.16,LAM,14,8)
for q in(26,86,146,206):
    luz((0,q+34,26),(0,q+34,0),7,5200,(.42,.52,1))
# arvores: tronco e folhas de verdade
FO=[mat(c,0,.55,bump=(4,.3)) for c in((.035,.085,.022),(.05,.10,.025),(.028,.065,.028))];TRO=mat((.09,.055,.035),0,.85,bump=(6,.8));AR=[]
for k in range(3):
    rg=np.random.default_rng(k);v=[];f=[]
    cc=rg.normal(0,1,(16,3))*[1.15,1.15,.7]+[0,0,4.6]
    for i in range(5200):
        c0=cc[i%16];d=rg.normal(0,1,3);d/=np.linalg.norm(d);p=c0+d*rg.uniform(.75,1.15);a=rg.normal(0,1,3);a/=np.linalg.norm(a);b=np.cross(a,rg.normal(0,1,3));b/=np.linalg.norm(b);z=rg.uniform(.09,.17);n=len(v);v+=[tuple(p-a*z),tuple(p+b*z*.5),tuple(p+a*z),tuple(p-b*z*.5)];f.append((n,n+1,n+2,n+3))
    d=bpy.data.meshes.new('ar');d.from_pydata(v,[],f);d.materials.append(FO[k]);AR.append(d)
def arvore(x,y):
    o=bpy.data.objects.new('ar',random.choice(AR));S.collection.objects.link(o);e=random.uniform(.8,1.12);o.location=(x,y,0);o.scale=(e,e,e*random.uniform(.9,1.1));o.rotation_euler=(0,0,random.random()*6);tubo([V((x,y,0)),V((x+.1,y,1.8)),V((x-.05,y+.1,4.2*e))],.13,TRO)
for s in(-1,1):
    for y in range(4,300,15):
        if random.random()<.72 and not 48<(y%60)<60:arvore(s*(10.9),y+random.uniform(-2,2))
TRA=mat((.4,.01,.01),0,.2,coat=1);FR=mat((1,1,1),0,.3,(1,.93,.78),30);TR_=mat((1,.05,.02),0,.3,(1,.03,.015),16);CAR=[]
for k in range(26+72):
    g=bpy.data.objects.new('car',None);S.collection.objects.link(g);d=1 if k%2 else -1;m=mat(random.choice([(.5,.5,.52),(.03,.03,.035),(.35,.03,.03),(.7,.7,.7),(.05,.1,.25)]),.3,.25,coat=1);vd=mat((.01,.012,.016),0,.06,coat=1)
    P=[(-2.1,.45),(-2.15,.85),(-1.35,1.0),(-.75,1.45),(.7,1.47),(1.45,1.02),(2.1,.82),(2.12,.45)];vv=[(sx_*(.86 if z<1.1 else .68),y_,z) for sx_ in(-1,1) for y_,z in P];n=len(P);ff=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)];o=malha(vv,ff,m);bv=o.modifiers.new('b','BEVEL');bv.width=.09;bv.segments=3;L_=[o,cx((0,-.02,1.24),(1.5,1.9,.32),vd,.05)]
    for sx_ in(-.6,.6):L_+=[cx((sx_,2.1,.72),(.38,.08,.15),FR if k<26 else vd,.02),cx((sx_,-2.13,.76),(.4,.07,.15),TR_ if k<26 else TRA,.02)]
    for a in(-.78,.78):L_+=[cil((a,b_,.33),.33,.2,mat((.015,.015,.015),0,.7),(0,R(90),0),v=24) for b_ in(-1.35,1.35)]
    for q in L_:q.parent=g
    if d<0:g.rotation_euler=(0,0,math.pi)
    if k>=26:g.location=((-1 if k%2 else 1)*7.15,8+(k-26)//2*6.1+random.uniform(-.4,.4)+(9 if ((k-26)//2*6.1)%60>44 else 0),0);continue
    CAR.append((g,d*random.choice([2.0,5.0]),random.uniform(-20,330),d*random.uniform(7,12)))
# fio-guia: a camera corre em cima dele e o dinheiro vai na frente
def ponto(i,k):
    a,b=V((PX-.3,PY[i],9.36)),V((PX-.3,PY[i+1],9.36));return a.lerp(b,k)-V((0,0,.48*4*k*(1-k)))
FG=Cam_([ponto(i,k/14) for i in range(12) for k in range(14)])
def rastro(P,w,m):
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=2;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for i,p in enumerate(P):s.points[i].co=(*p,1)
    c.bevel_factor_mapping_start=c.bevel_factor_mapping_end='SPLINE';o=bpy.data.objects.new('r',c);S.collection.objects.link(o);c.materials.append(m);return o
DI=mat((1,.4,.05),0,.3,(1,.40,.03),3.4);RG=rastro([FG(FG.L*i/900) for i in range(901)],.02,DI)
# rede inteira: outros pulsos correndo pelos fios da cidade
RD=[]
for k in range(20):
    s=random.choice([-1,1]);x=s*8.4+random.choice([-.8,-.3,.3,.8]) ;y=random.uniform(0,120);z=9.4
    P=[V((x,y+i*4,z-.5*abs(math.sin(i*.42)))) for i in range(60)]
    RD.append((rastro(P,  .022,DI),random.random(),random.uniform(.16,.34)))
for o in S.collection.objects:
    if o.parent is None:o.location+=X0
BR0=set()
for o in S.collection.objects:
    for sl in getattr(o,'material_slots',[]):BR0.add(sl.material)
for m in BR0:
    t=m.node_tree;out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];b=t.nodes['Principled BSDF'];lp=t.nodes.new('ShaderNodeLightPath');a=t.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-1/420;e=t.nodes.new('ShaderNodeMath');e.operation='EXPONENT';h=t.nodes.new('ShaderNodeMath');h.operation='SUBTRACT';h.inputs[0].default_value=1;k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.072,.044,.062,1);mi=t.nodes.new('ShaderNodeMixShader')
    t.links.new(lp.outputs['Ray Length'],a.inputs[0]);t.links.new(a.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],h.inputs[1]);t.links.new(h.outputs[0],k.inputs[0]);t.links.new(lp.outputs['Is Camera Ray'],k.inputs[1]);t.links.new(k.outputs[0],mi.inputs[0]);t.links.new(b.outputs[0],mi.inputs[1]);t.links.new(em.outputs[0],mi.inputs[2]);t.links.new(mi.outputs[0],out.inputs[0])
guarda(CC)
pl=bpy.data.lights.new('p','POINT');pl.color=OU;PO=bpy.data.objects.new('p',pl);S.collection.objects.link(PO);PO.visible_camera=PO.visible_glossy=PO.visible_transmission=False
BO=esf((0,0,0),1,mat((1,.6,.2),0,.3,(1,.50,.10),14))
RT_=rastro([TU(TU.L*i/900) for i in range(901)],.0055,DI)
# ================= camera
c=bpy.data.cameras.new('c');K=bpy.data.objects.new('c',c);S.collection.objects.link(K);S.camera=K;K.rotation_mode='QUATERNION';c.dof.use_dof=True;c.clip_start=.01;c.clip_end=2500
def olha(p,a,up):z=(p-a).normalized();x=up.cross(z).normalized();return mathutils.Matrix((x,z.cross(x),z)).transposed().to_quaternion()
T1,T2=2.55,4.75   # entra no visor | sai para a cidade
def sT(t):k=max(0,(t-T1)/(T2-T1));return .06+(TU.L-1.0)*(.30*k+.70*k**1.35)
def sC(t):k=(t-T2);return 5+k*21+1.4*k*k
def camera(t):
    if t<T1:
        k=ss(t/2.1);p=V((-.95,-2.0,.78)).lerp(V((-.30,-1.45,1.55)),k);a=V((.12,.15,.42)).lerp(V((.02,.42,.46)),k);le=40;up=(Z+V((.10*(1-k),0,0))).normalized();fo=(V((.25,.2,.55)).lerp(PV,ss((t-.2)/.9))-p).length;q=olha(p,a,up);fs=.9
        g=ss((t-1.72)/(T1-1.72))**1.6
        if g>0:p1=PV+NV*.07;q=q.slerp(olha(p1,PV-NV,(MP.to_3x3()@V((0,1,0))).normalized()),ss(g*1.4));p=p.lerp(p1,g);fo=max(.05,(PV-p).length);le=mx(40,24,g);fs=mx(.9,2.5,g)
        return p,q,le,fo,fs
    if t<T2:
        s=sT(t);k=ss((t-T1)/.5);p=TU(s);t_,x,y=TU.eixo(s+.5);r_=.35*math.sin((t-T1)*2.6);q0=olha(PV+NV*.07,PV-NV,(MP.to_3x3()@V((0,1,0))).normalized());q=q0.slerp(olha(p,TU(s+1.1),(y*math.cos(r_)+x*math.sin(r_)).normalized()),k);return p-(y*.09*k),q,mx(24,21,k),1.6,3.
    s=sC(t);k=ss((t-6.35)/1.9);p=FG(s)+V((.10,0,.50));a=FG(s+8)+V((.7,0,.1));pa=p.lerp(V((mx(-8,-1.5,k),FG(s).y-6*k,9.8+9.5*k)),k);aa=a.lerp(V((2,FG(s).y+80,8+3.5*k)),k);return X0+pa,olha(pa,aa,(Z+V((.16*math.sin((t-T2)*1.5)*(1-k),0,0))).normalized()),mx(24,30,k),mx(6,70,k),mx(1.6,8,k)
def cabeca(t):   # onde vai a luz do dinheiro
    if t<T1:
        p0=PV+NV*.03;return p0
    if t<T2:return TU(sT(t)+mx(.5,1.25,ss((t-T1)/.5)))
    return X0+FG(sC(t)+5.2+3*ss((t-6.3)/2))
def por(f):
    t=f/24;p,q,le,fo,fs=camera(t);K.location=p+V((math.sin(t*5.1),math.sin(t*3.7+1),math.sin(t*4.3+2)))*(.0025 if t<T2 else .012);K.rotation_quaternion=q;c.lens=le;c.dof.focus_distance=fo;c.dof.aperture_fstop=fs
    # cartao desce, encosta, segura
    k=ss((t-.15)/1.05);r_=ss((t-1.75)/.5);h=mx(1.35,.115,k)+.75*r_;b=V((mx(1.5,.33,k)+.9*r_,mx(-.15,.80,k)+.1*r_,.343+h));CT.location=MP@b;CT.rotation_mode='QUATERNION';rot=mathutils.Euler((R(mx(-24,-3,k)),R(mx(-30,-7,k)),R(mx(28,12,k))));CT.rotation_quaternion=(MP.to_quaternion()@rot.to_quaternion());HA.rotation_mode='QUATERNION';HA.rotation_quaternion=CT.rotation_quaternion@mathutils.Euler(HR).to_quaternion();HA.location=CT.location+CT.rotation_quaternion@V(HL)
    BO.location=cabeca(t);BO.scale=(1,1,1) if 0 else ((.0001,)*3 if t<T1 else (.017,)*3 if t<T2 else (.05,)*3);PO.location=BO.location+(V((0,0,.12)) if t>=T2 else V((0,0,0)))
    if t>=T1-.05:s=sT(min(t,T2))+mx(.5,1.25,ss((t-T1)/.5));RT_.data.bevel_factor_end=min(1,s/TU.L);RT_.data.bevel_factor_start=max(0,(s-.95)/TU.L)
    else:RT_.data.bevel_factor_end=RT_.data.bevel_factor_start=0
    s=sC(max(t,T2))+5.2+3*ss((t-6.3)/2);RG.data.bevel_factor_end=min(1,s/FG.L);RG.data.bevel_factor_start=max(0,(s-4.5)/FG.L)
    for o,ph,vv in RD:u=(ph+vv*t)%1.25;o.data.bevel_factor_end=min(1,u);o.data.bevel_factor_start=max(0,u-.10)
    for o,s0,a,rr,vv in PU:
        s=(s0+vv*(t-T1)*1.2)%TU.L;t_,x,y=TU.eixo(s);o.location=TU(s)+(x*math.cos(a)+y*math.sin(a))*rr;o.rotation_euler=t_.to_track_quat('Z','Y').to_euler()
    for g,x,y,vv in CAR:g.location=X0+V((x,(y+vv*t+30)%360-30,0))
    return t
HR=(R(0),R(180),R(90));HL=(1.40,0,.45)
KF=[(K,('location','rotation_quaternion')),(BO,('location',)),(PO,('location',)),(CT,('location','rotation_quaternion')),(HA,('location','rotation_quaternion'))]+[(o,('location','rotation_euler')) for o,*_ in PU]+[(g,('location',)) for g,*_ in CAR]+[(x.data,('bevel_factor_start','bevel_factor_end')) for x in [RT_,RG]+[o for o,*_ in RD]]
S.frame_start,S.frame_end=0,216
S.render.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.transparent_max_bounces=4;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=4;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.035;S.cycles.use_light_tree=True;S.render.resolution_x,S.render.resolution_y=W0,W0*16//9;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45;S.render.use_persistent_data=False;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];g=t.nodes.new('ShaderNodeTexCoord');x=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeValToRGB');E_=cr.color_ramp.elements;E_[0].position=.5;E_[0].color=(.085,.050,.060,1);E_[1].position=.80;E_[1].color=(.002,.004,.013,1);e=E_.new(.585);e.color=(.020,.018,.040,1);t.links.new(g.outputs['Generated'],x.inputs[0]);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1;t.links.new(x.outputs[2],mr.inputs[0]);t.links.new(mr.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],bg.inputs[0])
if __name__=='__main__' and PS>0:
    for f in ([int(x) for x in os.environ['LS'].split()] if 'LS' in os.environ else range(F0,F1,PS)):
        s=f'{PA}/{f:04d}.jpg'
        if os.path.exists(s):continue
        # chaves so em volta do quadro (borrao de movimento) e sem misturar trechos
        t=f/24;A_,B_,C_=t<T1+.15,T1-.35<t<T2,t>=T2
        for f2 in(f-1,f,f+1):
            q=min(max(f2/24,T1 if T1<=t<T2 else T2 if t>=T2 else -1),T2-1e-3 if T1<=t<T2 else T1-1e-3 if t<T1 else 99);por(q*24)
            for o,ks in KF:
                for k in ks:o.keyframe_insert(k,frame=f2)
        por(f);CA.hide_render=not A_;CB.hide_render=not B_;CC.hide_render=not C_;BO.hide_render=t<T1+.24;RT_.hide_render=not(T1+.24<=t<T2);pl.energy=0 if t<T1-.2 else .16 if t<T2 else 45;pl.shadow_soft_size=.03 if t<T2 else .1;bg.inputs[1].default_value=1 if t>=T2 else .15
        VI.image.filepath=AQ+f'tx/pos_{min(69,f):03d}.jpg';VI.image.reload()
        for i,m in enumerate(LED):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9 if t>1.22+i*.09 else .05
        S.frame_set(f);c.dof.focus_distance,c.dof.aperture_fstop,c.lens=camera(t)[3],camera(t)[4],camera(t)[2];S.render.filepath=s;bpy.ops.render.render(write_still=True)
