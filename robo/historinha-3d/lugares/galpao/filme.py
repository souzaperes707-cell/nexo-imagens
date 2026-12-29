import sys,hashlib,subprocess,json
from palco3d import *
from tempo import *
F=24;W,H=720,1280;SP=EQ+'spr/';os.makedirs(SP,exist_ok=True)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
def ondas():
    global ONDA;ONDA={}
    for a,k,q in VO:
        f=EQ+'voz/'+k+'.wav'
        if os.path.exists(f):
            import wave;w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;sr=w.getframerate();e=np.array([np.sqrt((x[max(0,int((i/F-.02)*sr)):int((i/F+.05)*sr)+1]**2).mean()) for i in range(int(len(x)/sr*F)+1)]);ONDA[k]=e/(np.percentile(e,92)+1e-6)
        else:ONDA[k]=.5+.5*np.sin(np.arange(int(d(k)*F))*1.9)
ondas()
def fala(n,T):
    for a,k,q in VO:
        if q==n and 0<=T-a<d(k):
            e=ONDA[k][min(len(ONDA[k])-1,int((T-a)*F))];return .9 if e>1.6 else .5 if e>.25 else 0
    return 0
def quem(T):
    for a,k,q in VO:
        if -.15<=T-a<d(k)+.1:return q
FASE_P=dict(helena=0,rafaelJ=1.1,davi=.5,maira=1.9,vargas=2.4,nando=1.5)
def C(n,p,g,T,z=1.,tom=(.80,.73,.70),**o):
    """um personagem no instante T"""
    k=fala(n,T);o={**dict(ex={'helena':'preocupado','rafaelJ':'firme','davi':'firme','maira':'neutro','vargas':'firme','nando':'neutro'}[n]),**o}
    if k:o['talk']=k
    if (T+FASE_P[n])%3.1<.13:o['blink']=1
    if 'fase' in o:o['fase']=round(o['fase']*24)%24/24
    else:o.update(passo=0,bal=0)
    if 'mao' in o:o['mao']={s:[int(round(v/3)*3) for v in q] for s,q in o['mao'].items()}
    return dict(n=n,p=np.array(p,float),g=int(round(g/5)*5)%360,o=o,tom=tom,z=z)
def cena_em(T):
    n=[k for k,(a,b) in S.items() if a<=T+1e-6<b][0];a,b=S[n];t=T-a;L=b-a;E=dict(n=n,t=t,L=L,porta=0.,van=(0,0),luz=0,esc=(.80,.72,.70),aro=(255,205,120),lado=1,G=[],key=n,zoom=1.,sac=0);TM=(.80,.73,.70)
    def cam(p,al,f):E.update(pos=p,al=al,fov=f)
    if n=='chega':
        y=99-25*(t/L)**.95;cam((-1.8,60.5,.75),(.9,78,1.9),48);E.update(van=(1.9-VX,y-VY),luz=1,key=None)
    elif n=='fuga':
        u=t/L;y=75-18*u;cam((-2.9+1.1*u+.02*math.sin(t*17),y-9.2+2.0*u,1.25+.03*math.sin(t*13)+.25*u),(1.7,y-1.2,1.35+.02*math.sin(t*15)),46);E.update(van=(1.9-VX,y-VY),luz=1,key=None,esc=(.78,.72,.70))
    elif n=='roda':
        q=1.25;y=2.9*(1-min(1,t/q))**2;E.update(van=(0,y),luz=1 if t<2.0 else 0,key='roda%d'%(1 if t<2 else 0) if t>q else None,esc=(.70,.66,.66),sac=.004*math.exp(-abs(t-q)*9)*(t>q-.1));cam((VX-2.7,VY-3.3,.42),(VX-.8,VY-1.85,.55),44)
    elif n=='pe':
        h=.42*(1-ss(.12,.52,t));E['G']=[C('nando',(VX+1.45+.0,VY-1.6,-.05+h),35,T,tom=(.80,.74,.70),fase=.02,passo=.9)];E['esc']=(.82,.76,.74);cam((VX+3.4,VY-2.2,.20),(VX+1.0,VY-1.5,.06),20)
    elif n=='frente':
        v=1.05;y=57.6-v*t
        for i,(q,x,dy,e) in enumerate((('vargas',-.1,0,'firme'),('nando',1.0,.75,'firme'),('davi',-1.36,.95,'firme'),('maira',1.92,1.55,'neutro'),('helena',-.93,1.95,'preocupado'),('rafaelJ',.42,2.05,'firme'))):
            gi=0 if q!='vargas' else 38*ss(.7,1.0,t)*(1-ss(1.6,1.9,t))-38*ss(2.3,2.6,t)*(1-ss(3.2,3.5,t));E['G'].append(C(q,(x,y+dy,-.05),gi,T,ex=e,fase=v*t/.80+i*.29))
        cam((.4+.04*math.sin(t*1.9),y-6.1,1.72+.015*math.sin(t*9)),(.4,y+1.3,1.22),56);E['key']=None
    elif n=='lado':
        v=1.05;y0=49.6-v*t
        for i,(q,x,dy) in enumerate((('vargas',1.0,0),('nando',1.9,.8),('helena',1.0,1.6),('rafaelJ',1.9,2.4),('maira',1.0,3.2),('davi',1.9,4.0))):
            gi=90
            if q=='davi':gi=90+100*ss(1.1,1.4,t)*(1-ss(2.1,2.4,t))
            E['G'].append(C(q,(x,y0+dy,-.05),gi,T,fase=v*t/.80+i*.29))
        cy=y0+1.9-.35*(t/L-.5);cam((-10.9,cy,1.4+.01*math.sin(t*9)),(1,cy,1.35),40);E['key']=None
    elif n=='porta':
        h=1.95*ss(.55,1.55,t)+.03*math.sin(t*40)*(.55<t<1.5);E['porta']=h
        for i,(q,x,y,s) in enumerate((('nando',-.2,43.2,1.75),('vargas',1.35,44.5,3.75),('maira',-1.45,44.5,2.05),('helena',-.65,45.5,2.35),('rafaelJ',.45,45.4,2.15),('davi',1.75,46.1,2.45))):
            u=max(0,t-s);yy=y-1.45*u*min(1,u/.3+.4)
            if yy<37.5:continue
            tm=tuple(np.array(TM)*(1 if yy>42 else max(.22,1-(42-yy)*.75)));k=dict(tom=tm)
            g=180
            if q=='vargas':g=180-150*ss(1.7,2.1,t)*(1-ss(3.35,3.7,t))
            if q=='davi' and t<1.6:g=165
            if u>0:k['fase']=1.45*u/.85+i*.3
            elif q=='nando':
                hy=-max(150,min(455,(h+.12)*320));k['mao']={'1':[60,34,hy],'-1':[-60,34,hy]}
            E['G'].append(C(q,(x,yy,-.05 if yy>42 else 0),g,T,**k))
        cam((.15,55.4,1.6),(.15,42,2.1),46);E['key']=f'p{h:.3f}';E['zoom']=1+.03*t/L
    elif n=='fecha':
        h=1.95*(1-ss(.55,1.25,t)**1.4);E['porta']=h;ap=ss(1.05,1.3,t);k=1-.42*ap;E['esc']=tuple(np.array((.44,.36,.34))*k);tm=tuple(np.array((.30,.23,.22))*k);E['aro']=tuple(np.array((255,190,130))*(1-.75*ap))
        hy=-max(130,min(455,(h+.05)*320))
        for i,(q,x,y,g,vv) in enumerate((('vargas',.35,41.1,180,0),('nando',-1.15,38.6,10,1),('maira',-.35,37.9,0,1),('helena',1.62,40.6,350,1),('rafaelJ',.85,38.7,350,1),('davi',1.78,38.4,340,1))):
            o=dict(tom=tm)
            if q=='vargas':
                if t<1.45:o['mao']={'1':[56,34,hy],'-1':[-56,34,hy]}
                g=180-170*ss(1.6,2.0,t)
            else:
                r=max(0,.7-t);y+=1.2*r
                if r>0:o['fase']=1.2*(.7-r)/.85+i*.3
                elif .8<t<2.3:g=(180+ (-1)**i*20)*ss(.8,1.05,t)*(1-ss(1.9,2.25,t))+g*(1-ss(.8,1.05,t)*(1-ss(1.9,2.25,t))) if g<180 else 360-(360-(180-(-1)**i*20))*ss(.8,1.05,t)*(1-ss(1.9,2.25,t))-(360-g)*(1-ss(.8,1.05,t)*(1-ss(1.9,2.25,t)))
            E['G'].append(C(q,(x,y,0),g,T,**o))
        cam((.2,29.6,1.45),(.2,42,1.75),46);E['key']=f'f{h:.3f}';E['sac']=.006*math.exp(-max(0,t-1.25)*10)*(t>1.22)
    else:
        q=quem(T);TL=(.93,.93,.96);E['aro']=(130,215,255);E['esc']=(1,1,1)
        if n=='luz':
            br=0 if t<.30 else 1 if t<.38 else .15 if t<.46 else .9 if t<.52 else .25 if t<.60 else 1
            E['esc']=(.17+.83*br,)*3;TL=tuple(np.array(TL)*(.14+.86*br));E['aro']=tuple(np.array((130,215,255))*(.25+.75*br));k=ss(1.0,1.5,t)
            tec=6*math.sin(T*23);ma={'1':[20,60,-232+tec],'-1':[-20,60,-232-tec]}
            E['G']=[C('maira',(-4.9,32.3,0),0,T,tom=TL,mao=ma),C('rafaelJ',(-6.1,32.7,0),20+25*k,T,tom=TL,mao={'1':[70,40,-250-60*k],'-1':[-66,10,-185]} if k>.02 else {'1':[70,20,-190],'-1':[-66,10,-185]}),C('helena',(-3.75,32.8,0),340-30*k,T,tom=TL),C('nando',(-3.02,31.7,0),325-20*k,T,tom=TL),C('davi',(-6.75,31.6,0),35+15*k,T,tom=TL),C('vargas',(-.62,41.0,0),200,T,tom=TL)]
            cam((-4.6,21.6,2.0),(-4.75,33,1.02),46);E['zoom']=1+.04*ss(0,L,t)
        elif n=='rafa':
            s=math.sin(t*2.6);E['G']=[C('rafaelJ',(-6.1,32.7,0),25,T,tom=(1.0,.90,.84),mao={'1':[82,62,-262-16*s],'-1':[-70,20,-200]}),C('davi',(-6.95,36.6,0),40,T,tom=TL)];cam((-6.0,29.7,1.45),(-6.08,32.7,1.36),36);E['zoom']=1+.05*t/L
        elif n=='nando':
            g1=ss(.3,.7,t);g2=ss(d('06')*.5,d('06')*.5+.4,t);s=math.sin(t*3.1);E['G']=[C('nando',(-2.95,31.7,0),325,T,tom=(1.0,.90,.84),ex='firme' if g2>.5 else 'neutro',mao={'1':[84+12*g2,50,-200-(70+10*s)*g2],'-1':[-84,50,-200-(78+8*s)*g1]}),C('vargas',(-3.95,37.2,0),200,T,tom=(.75,.75,.8))];cam((-3.15,28.6,1.42),(-3.0,31.7,1.33),36);E['zoom']=1+.05*t/L
        elif n=='helena':
            E['G']=[C('helena',(-3.7,32.8,0),325,T,tom=(1.0,.90,.84),mao={'1':[24,58,-268],'-1':[-22,58,-262]})];cam((-3.95,29.95,1.45),(-3.78,32.8,1.37),36);E['zoom']=1+.05*t/L
        elif n=='maira':
            tec=5*math.sin(T*21)*(1 if t<L*.35 or t>L*.75 else .2);up=ss(L*.33,L*.42,t);E['G']=[C('maira',(-4.9,32.3,0),15*(1-up)-12*up,T,tom=(1.0,.90,.82),ex='firme' if up>.5 else 'neutro',mao={'1':[22,60,-226+tec],'-1':[-22-50*up,60,-226-tec-60*up]})];cam((-4.75,29.9,1.45),(-4.95,32.3,1.40),34);E['zoom']=1+.07*t/L
        elif n=='vargas':
            u=ss(.2,.55,t);E['G']=[C('vargas',(1.7,41.0,0),210+125*u,T,tom=(.86,.84,.9))];cam((.7,37.6,1.5),(1.55,41.2,1.38),36);E['zoom']=1+.05*t/L;E['esc']=(.8,.78,.78)
    return E
def nome(o):return hashlib.md5(json.dumps([o['n'],o['g'],o['o']],sort_keys=True).encode()).hexdigest()[:14]
GRANDE=('pe','rafa','nando','helena','maira','vargas')
def svgpng(a):
    k,z=a;import cairosvg;cairosvg.svg2png(url=SP+k+'.svg',write_to=SP+k+'.png',output_width=int(380*z),output_height=int(700*z));os.remove(SP+k+'.svg')
def sprites(fr):
    J={}
    for i in fr:
        E=cena_em(i/F) if S['tela'][0]>i/F else None
        if E:
            for c in E['G']:
                z=2.6 if E['n'] in GRANDE else 1.3;k=nome(c)+('g' if z>2 else '');J[k]=(c,z)
    J={k:v for k,v in J.items() if not os.path.exists(SP+k+'.png')};print('sprites',len(J),flush=True)
    json.dump([[k,c['n'],c['g'],c['o']] for k,(c,z) in J.items()],open(SP+'l.json','w'))
    subprocess.run(['node','--input-type=module','-e',f"import {{giraAnda as G}} from '{EQ}figura.mjs';import fs from 'fs';for(const [k,n,g,o] of JSON.parse(fs.readFileSync('{SP}l.json')))fs.writeFileSync('{SP}'+k+'.svg','<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"-190 -660 380 700\">'+G(n,g,o)+'</svg>')"],check=True)
    from multiprocessing import Pool
    with Pool(2) as p:p.map(svgpng,[(k,z) for k,(c,z) in J.items()],8)
class Set:
    def __init__(s):
        s.c=c=cena(0,(VX,VY),True);LGR.comeca();LGR.veiculo('furgao',40,VY,0,COR,True,z=-.05,aceso=False);LGR.fecha();LGR.exporta(c)
        s.on=arranca(c,VX-1.35,VX+1.35,VY-3.3,VY+3.3,3.);s.off=arranca(c,38.6,41.4,VY-3.3,VY+3.3,3.);s.off[0][:,0::3]-=40-VX
        s.pt=arranca(c,-3.01,3.01,41.99,42.145,4.9);print('furgao',len(s.on[0]),len(s.off[0]),'porta',len(s.pt[0]),flush=True)
        c.gente=2*len(s.on[0])+len(s.pt[0])+80;s.m=m=motor.Motor(c,'noite');s.mt=int(np.argmax(m.T[:,6]));s.X=m.X.copy();liso(m);s.XL=m.X.copy();m.X[:]=s.X;s.cache={}
    def atores(s,E):
        dx,dy=E['van'];src=s.on if E['luz'] else s.off;v=src[0].copy();w=v.reshape(-1,3,3)
        if dy:                                  # rodas giram com o avanco
            ang=(dy)/.35;ca,sa=math.cos(ang),math.sin(ang)
            for ey in(.95-2.85,4.55-2.85):
                Y,Z=w[...,1]-(VY+ey),w[...,2]-.30;k=((np.hypot(Y,Z)<.362)&(np.abs(np.abs(w[...,0]-VX)-.885)<.17)).all(1);y,z=Y[k],Z[k];w[k,:,1]=VY+ey+y*ca-z*sa;w[k,:,2]=.30+y*sa+z*ca
        w[...,0]+=dx;w[...,1]+=dy
        p=s.pt[0].copy();q=p.reshape(-1,3,3);q[...,2]+=E['porta'];k=q[...,2].min(1)<4.8
        return [(v,src[2],np.zeros_like(v),src[1]),(p[k],s.pt[2][k],np.zeros_like(p[k]),s.pt[1][k])],[(VX+dx,VY+dy+k,-.05,1.05) for k in(-2,-.7,.7,2)]
    def fundo(s,E,i):
        if E['key'] and E['key'] in s.cache:return s.cache[E['key']]
        m=s.m;pos,al=np.array(E['pos'],float),np.array(E['al'],float);A,sh=s.atores(E);m.atores(A,sh);m.X[:]=s.X
        a=m.quadro(pos,al,E['fov'],W,H,2,0,0 if E['key'] else i);r,u,dd=m.eixo(pos,al);foc=.5/math.tan(math.radians(E['fov'])/2);m.X[:]=s.XL;l=m.bruto(pos,r,u,dd,foc,W,H,2);m.X[:]=s.X
        l=cv2.LUT(l,np.clip((np.arange(256)/255)**.6*255,0,255).astype(np.uint8));im=traco(a,l,lin=3);b0=m._q(pos,(r,u,dd),foc,W//2,H//2,1)
        s.cache={k:v for k,v in list(s.cache.items())[-2:]};R=(im,b0,pos,r,u,dd,foc,A,sh)
        if E['key']:s.cache[E['key']]=R
        return R
    def quadro(s,E,i):
        im,b0,pos,r,u,dd,foc,A,sh=s.fundo(E,i);m=s.m;im=im.copy();P=lambda p:(lambda q:(q@r/(q@dd)*foc*H+W/2,H/2-q@u/(q@dd)*foc*H,q@dd))(np.array(p,float)-pos)
        if E['n']=='porta' and E['porta']>.02:   # la dentro ainda esta escuro
            mk=np.zeros((H,W),np.uint8);cv2.fillPoly(mk,[np.array([P((x,42.1,z))[:2] for x,z in((-3,-.05),(3,-.05),(3,E['porta']-.04),(-3,E['porta']-.04))],np.int32)],255);k=cv2.GaussianBlur(mk.astype(np.float32)/255,(0,0),1.2)[...,None];im=(im*(1-.86*k)).astype(np.uint8)
        im=np.clip(im*np.array(E['esc']),0,255).astype(np.uint8);T_=E['t'];L=[]
        for c in E['G']:
            x,y,z=c['p'];alt=1.75;cx,pe,zz=P((x,y,z));to=P((x,y,z+alt))[1]
            if E['n']=='pe':vis=np.ones((H,W),np.float32)
            else:
                rr=np.array([r[0],r[1],0]);rr/=np.linalg.norm(rr);p=[np.array([x,y,z])+rr*a*.75+np.array([0,0,h]) for a,h in((-1,0),(1,0),(1,2.15),(-1,2.15))];tri=np.array([np.r_[p[0],p[1],p[2]],np.r_[p[0],p[2],p[3]]],np.float32)
                m.atores(A+[(tri,np.full(2,s.mt,np.int32))],sh);b1=m._q(pos,(r,u,dd),foc,W//2,H//2,1);df=(np.abs(b1.astype(int)-b0).max(2)>5).astype(np.uint8);df=cv2.morphologyEx(df,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));ct,_=cv2.findContours(1-df,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE);[cv2.drawContours(df,[k],-1,1,-1) for k in ct if cv2.contourArea(k)<W*H/4*.012]
                yb=int(pe/2)-3
                if 4<yb<H//2:df[yb:min(H//2,yb+int((pe-to)*.05))]=df[max(0,yb-4):yb].max(0)
                vis=cv2.GaussianBlur(cv2.resize(df,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32),(0,0),.8)
            L.append((zz,c,cx,pe,pe-to,vis))
        for zz,c,cx,pe,h,vis in sorted(L,key=lambda q:-q[0]):
            g=E['n'] in GRANDE;sz=2.6 if g else 1.3;p=cv2.imread(SP+nome(c)+('g' if g else '')+'.png',-1);k=h/560/sz;ry=1+.004*math.sin((i/F+FASE_P[c['n']])*2.1) if 'fase' not in c['o'] else 1
            M=np.float32([[k,0,cx-190*sz*k],[0,k*ry,pe-660*sz*k*ry]]);p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR);al=p[...,3].astype(np.float32)/255;cc=p[...,:3].astype(np.float32)*np.array(c['tom'],np.float32);q=max(2,int(h*.007));ch=(al>.6).astype(np.float32);rm=cv2.GaussianBlur(ch*(1-np.roll(ch,q*E['lado'],1)),(0,0),1.2)[...,None]*.6
            cc=cc*(1-rm)+np.array(E['aro'],np.float32)*rm;al=(al*vis)[...,None];im=(im*(1-al)+cc*al).astype(np.uint8)
        if E['luz']:                              # farois
            o=im.astype(np.float32)
            for s_ in(-1,1):
                x,y,zz=P((VX+E['van'][0]+s_*.78,VY+E['van'][1]-2.75,.80))
                if zz>.5:
                    R=min(.55*foc*H/zz,120);br_=.55 if zz<4 else 1.;yy,xx=np.mgrid[0:H,0:W];o+=np.exp(-((xx-x)**2+(yy-y)**2)/(2*(R*.55)**2))[...,None]*np.array((150,205,225))*.75*br_+np.exp(-((xx-x)**2/(2*(R*2.6)**2)+(yy-y-R*.6)**2/(2*(R*.7)**2)))[...,None]*np.array((90,150,175))*.35*br_
            im=np.clip(o,0,255).astype(np.uint8)
        if E['n'] in('roda','pe'):                # poeira
            t0=.5 if E['n']=='roda' else .5;q=T_-t0;rg=np.random.default_rng(4);o=im.astype(np.float32);yy,xx=np.mgrid[0:H,0:W]
            bx,by=(400,1060) if E['n']=='roda' else (420,890)
            for j in range(9):
                a=q-j*(.09 if E['n']=='roda' else .0)
                if 0<a<1.3:
                    x=bx+rg.choice((-1,1))*rg.uniform(90,230)+a*rg.uniform(-90,170);y=by-a*rg.uniform(10,60);R=rg.uniform(22,46)*(1+a*1.6);o+=(np.array((120,128,140))-o)*(np.exp(-((xx-x)**2+((yy-y)*1.5)**2)/(2*R*R))*.42*(1-a/1.3))[...,None]
            im=np.clip(o,0,255).astype(np.uint8)
        z=E['zoom']+(.012 if E['sac'] else 0)
        if z!=1 or E['sac']:rg=np.random.default_rng(i);dx,dy=rg.uniform(-1,1,2)*E['sac']*H;im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)+dx],[0,z,H*.46*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return im
def tela(t,L):
    import cairosvg
    n=12;x='';V=[230,300,190,270,340,210,280,250,320,180,290,240];fun=['FINANÇAS','MÍDIA','LOGÍSTICA','JURÍDICO','DADOS','SEGURANÇA','CONTRATOS','SAÚDE','OBRAS','ENERGIA','REDES','ARQUIVO']
    for i in range(n):
        if t>.12+i*.07:y=350+i*31;x+=f'<text x="88" y="{y+9}" font-family="DejaVu Sans Mono" font-size="17" fill="#4f93ad">{i+1:02d}</text><rect x="124" y="{y-3}" width="{V[i]}" height="12" rx="3" fill="#2f6f8c"/><rect x="500" y="{y-5}" width="{60+V[i]//4}" height="16" rx="3" fill="#24536b"/>'
    if t>1.05:x+=f'<text x="88" y="{350+12*31+9}" font-family="DejaVu Sans Mono" font-size="17" fill="#ff5a4d">13</text><rect x="124" y="{350+12*31-4}" width="440" height="15" rx="3" fill="none" stroke="#ff5a4d" stroke-width="2" stroke-dasharray="7 6"/>'
    if t>1.45:x+='<text x="88" y="306" font-family="DejaVu Sans Mono" font-weight="bold" font-size="42" fill="#d9f3ff">LÍDER MASTER — 13</text>'+(f'<rect x="537" y="270" width="26" height="44" fill="#ff5a4d"/>' if (t-1.45)%.9<.5 else '')
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1280" width="1440" height="2560"><rect width="720" height="1280" fill="#0b1420"/><rect x="30" y="215" width="660" height="640" rx="26" fill="#22262d" stroke="#3f4652" stroke-width="4"/><rect x="58" y="243" width="604" height="566" rx="8" fill="#0c2133"/>{x}<path d="M30 855 h660 l30 90 h-720z" fill="#2c3139"/><path d="M60 880 h600 M48 910 h624" stroke="#434a56" stroke-width="12" stroke-dasharray="38 10"/></svg>'
    a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=s.encode()),np.uint8),1);z=.5*(1+.13*ss(1.3,L,t));cx,cy=2*(330+30*0),2*300;M=np.float32([[z,0,360-720*z],[0,z,640-1280*z+(1280-cy)*(z-.5)*1.0]]);a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA)
    yy,xx=np.mgrid[0:H,0:W];g=np.exp(-((xx-360)**2+(yy-560)**2)/(2*430**2))[...,None];a=np.clip(a*(.72+.36*g),0,255);a[::3]*=.95
    if L-t<.12:a*=max(0,(L-t)/.12)
    return a.astype(np.uint8)
def main(fr,out):
    out=EQ+out
    os.makedirs(out,exist_ok=True);s=None
    for i in fr:
        T=i/F
        if T>=S['tela'][0]-1e-6:im=tela(T-S['tela'][0],S['tela'][1]-S['tela'][0])
        else:
            s=s or Set();im=s.quadro(cena_em(T),i)
        cv2.imwrite(f'{out}/{i:04d}.jpg',im,[1,95])
        if i%24==0:print(i,flush=True)
if __name__=='__main__':
    N=int(FIM*F)
    if sys.argv[1]=='sprites':sprites(range(N))
    elif sys.argv[1]=='amostra':
        fr=sorted({int((a+(b-a)*q)*F) for a,b in S.values() for q in(.12,.45,.85)});sprites(fr);main(fr,sys.argv[2])
    else:main(range(int(sys.argv[1]),min(N,int(sys.argv[2]))),sys.argv[3])
