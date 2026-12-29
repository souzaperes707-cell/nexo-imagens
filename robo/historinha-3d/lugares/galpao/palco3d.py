import sys,os,math,json,subprocess,cv2,numpy as np
os.chdir('/home/claude/cen/cenarios-pionopolis/scripts');sys.path[:0]=['.','/home/claude/cen']
import blender_lugares as LGR,motor,base
from base import *
from traco import traco,liso
exec("def arranca"+open('/home/claude/cen/cenarios-pionopolis/exemplos/teaser2_filme.py').read().split('def arranca')[1].split('def proj')[0])
EQ='/home/claude/equipe/';COR='#8C8478';VX,VY=4.6,52.5
fio=LGR.fio;_cid=LGR.cidade
def _longe(c,**k):_cid(c,caixote=(-300,300,-300,300))   # Peres 28/12: o galpao NAO fica no meio da cidade
LGR.cidade=_longe
def ermo():
    """fundo de rua sem saida: terra, mato, muro velho, sucata sob lona, um poste so (e ele falha)"""
    import random;r_=random.Random(8)
    for n,c_,g in(('terra','#6A5F52',1.),('muroV','#8A7565',.95),('muroR','#9A8F82',.95),('zincoV','#6E6259',.7),('lona','#4C5F58',.9),('mato1','#4C6B3A',.9),('mato2','#5E7A41',.9),('tab','#6E5640',.9),('zincoT','#5D666C',.6),('trilha','#51483E',1.)):mat(n,c_,g,suja=.4)
    caixa('terra',MUNDO,-60,60,42.2,130,-.3,-.045)
    for y0 in range(43,118,9):                                   # trilha de pneu
        for s in(-1,1):caixa('trilha',MUNDO,1.9+s*.8-.16,1.9+s*.8+.16,y0,y0+9,-.05,-.043)
    def muro(q,u0,u1,m,h):
        u=u0
        while u<u1:
            l=min(r_.uniform(4,6),u1-u);hh=h+r_.uniform(-.35,.25);caixa(m,q,u,u+l,-.18,0,-.1,hh);caixa('concE',q,u-.02,u+l+.02,-.24,.05,hh,hh+.12);caixa('concE',q,u-.14,u+.14,-.22,.08,-.1,hh+.12);u+=l
    muro(Q((9.2,0,0),(0,1,0),(-1,0,0)),42,92,'muroV',2.9);muro(Q((-15.5,0,0),(0,1,0),(1,0,0)),42,70,'muroR',2.6)
    muro(Q((-6.5,0,0),(0,1,0),(1,0,0)),70,100,'muroV',3.);muro(Q((0,70,0),(1,0,0),(0,-1,0)),-15.5,-6.5,'muroV',2.8)
    muro(Q((0,104,0),(1,0,0),(0,-1,0)),-14,16,'muroR',3.2)       # a rua acaba: curva no escuro
    for x,y,l,p,h in((14,60,9,14,5.2),(13.5,80,8,16,4.4),(-13,86,11,15,5.),(-22,56,10,18,4.6)):   # barracoes baixos, sem janela acesa
        caixa('zincoV',MUNDO,x-l/2,x+l/2,y-p/2,y+p/2,0,h);quad('zincoT',[(x-l/2-.3,y-p/2-.3,h),(x+l/2+.3,y-p/2-.3,h),(x+l/2+.3,y+p/2+.3,h+1.4),(x-l/2-.3,y+p/2+.3,h+1.4)],[(0,0),(l,0),(l,p),(0,p)])
    for x,y,h,rr in((12.5,48.5,8,2.7),(12,70,9.5,3.1),(11.5,90,9,3.),(-18.5,49,8.5,2.9),(-19,63,10,3.3),(-10,76,8.5,2.7),(-9.8,95,10,3.2),(-3,109,10.5,3.6),(5,108,9,3.4),(12,107,11,3.8),(-14,108,11,3.8),(20,98,12,4)):LGR.copa(x,y,h,rr)
    def tufo(x,y,k=1.):
        for _ in range(int(16*k)):
            a=r_.uniform(0,6.28);d=r_.uniform(0,.35)*k;x0,y0=x+math.cos(a)*d,y+math.sin(a)*d;h=r_.uniform(.25,.75)*k;b=r_.uniform(0,6.28);w=.035;dx,dy=math.cos(b)*.22*h,math.sin(b)*.22*h;quad(r_.choice(['mato1','mato2']),[(x0-w,y0,-.06),(x0+w,y0,-.06),(x0+dx+w*.2,y0+dy,h),(x0+dx-w*.2,y0+dy,h)])
    for y in np.arange(43.5,92,1.15):tufo(8.75+r_.uniform(-.35,.2),y,r_.uniform(.7,1.5));tufo((-15 if y<70 else -6)+r_.uniform(-.2,.5),y,r_.uniform(.7,1.5))
    for x in(-10.5,-8,-5.6,4.4,6.2,8):tufo(x,42.6,1.2)
    def sob_lona(x,y,a,b,h):
        V=[[ (x+u*a/2*(1.12 if k==0 else 1),y+v*b/2*(1.12 if k==0 else 1),z) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))] for k,z in((0,-.04),(1,h*.72),(2,h))]
        V[2]=[(x+(p[0]-x)*.72,y+(p[1]-y)*.72,h) for p in V[1]]
        for A_,B_ in((V[0],V[1]),(V[1],V[2])):
            for i in range(4):j=(i+1)%4;quad('lona',[A_[i],A_[j],B_[j],B_[i]],[(0,0),(2,0),(2,1),(0,1)])
        quad('lona',V[2]);[fio((x-a*.58,y+t*b*.3,h*.3),(x+a*.58,y+t*b*.3,h*.3),-h*.2,'preto',.02,2) for t in(-1,1)]
    sob_lona(-12.6,57,2.2,4.4,1.5);sob_lona(-12.8,50.5,2.,2.4,1.1)
    for p in((7.7,58.5,0),(8.1,59.3,0),(7.6,60.1,0),(-6.9,43.3,0),(-7.7,43.4,0)):peca('barrel',p)
    for x,y,t in((8,64,10),(8.1,65.4,-8),(-12.8,62.5,20)):peca('pallet',(x,y,0),t);peca('crate',(x,y,.15),t+12,alt=.7)
    for y in(56,):
        cil('tab',(-6.2,y,-.2),.13,7.2,9,.10);caixa('tab',MUNDO,-6.9,-5.5,y-.05,y+.05,6.5,6.62);fio((-6.2,y,6.55),(8.8,42.4,6.6),.8);fio((-6.2,y,6.55),(-6.8,98,7),1.4);cil('ferro',(-5.6,y,6.0),.17,.14,12);cil('lampada',(-5.6,y,5.95),.13,.05,12);luz('POINT',(-5.6,y,5.7),190,(1,.72,.42),.2)
def cena(porta=0.,van=None,farol=False,mesa=True):
    """porta: altura ja levantada (0 fechada, 4.6 aberta)"""
    c,_=LGR.galpao();arranca(c,-.6,3.2,31.5,38.5,3.2);arranca(c,-9,-1,47,56,3.2)
    LGR.comeca()
    mat('porta','#8C949B',.6,suja=.3) if 'porta' not in base.M else None;mat('tampo','#6B4A32',.7);mat('ferroE','#30343A',.5);mat('piso_y','#4C5157',.9)
    z=porta
    while z<4.8:caixa('porta',MUNDO,-3,3,42.02,42.10,z,min(4.8,z+.17));caixa('ferroE',MUNDO,-3,3,42.10,42.115,z+.165,min(4.8,z+.19));z+=.19
    caixa('ferroE',MUNDO,-3,3,42.0,42.14,max(0,porta-.06),porta+.05)
    for s in(-1,1):caixa('ferroE',MUNDO,*sorted((s*3,s*3.14)),41.95,42.2,0,4.9)
    if porta>1.2:cil('ferroE',(0,42.05,4.95),.01,.01,6)
    caixa('ferroE',MUNDO,-3.2,3.2,41.7,42.2,4.8,5.25)
    cil('ferro',(-3.9,42.3,4.0),.16,.12,12);cil('lampada',(-3.9,42.3,3.94),.13,.05,12);luz('POINT',(-3.9,42.9,3.8),260,(1,.78,.5),.2)
    if mesa:
        peca('black_table',(-4.6,31.2,0),0);peca('laptop',(-4.95,31.15,.75),180,cor='#3A3F47');peca('desk',(-7.6,31.0,0),90);peca('desk_lamp1',(-4.05,31.2,.75),30);peca('tableFan',(-3.95,30.95,.75),200) if 0 else None
        peca('whiteBoard',(-8.9,33.6,0),90);peca('crate',(-2.3,32.6,0),12,alt=.62);peca('crate',(-1.2,30.4,0),-20,alt=.62);peca('pallet',(-8.8,28.6,0),0)
        luz('POINT',(-4.9,32.2,1.25),30,(.45,.72,1),.2)
    ermo()
    if van:LGR.veiculo('furgao',van[0],van[1],van[2] if len(van)>2 else 0,COR,True,z=-.05,aceso=farol)
    LGR.fecha();LGR.exporta(c);c.dentro=False;c.chao=-.05;c.gente=80;return c
PED=[]
def spr(n,g,o):
    k=json.dumps([n,round(g),o],sort_keys=True);f=EQ+'sp/'+str(abs(hash(k))%10**10)
    subprocess.run(['node','-e',f"import('{EQ}figura.mjs').then(m=>require('fs').writeFileSync('{f}.svg','<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"-190 -660 380 700\" width=\"1140\" height=\"2100\">'+m.giraAnda('{n}',{g},{json.dumps(o)})+'</svg>'))"],check=True)
    import cairosvg;return cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=f+'.svg'),np.uint8),-1)
def foto(m,pos,al,fov,gente,saida,W=720,H=1280,tom=(.92,.86,.82),aro=(255,205,120),lado=1,esc=1.,pos2=None):
    pos,al=np.array(pos,float),np.array(al,float);X=m.X.copy();a=m.quadro(pos,al,fov,W,H,2);r,u,d=m.eixo(pos,al);foc=.5/math.tan(math.radians(fov)/2);liso(m);l=m.bruto(pos,r,u,d,foc,W,H,2);m.X[:]=X
    l=cv2.LUT(l,np.clip((np.arange(256)/255)**.6*255,0,255).astype(np.uint8));im=traco(a,l,lin=3)
    if esc!=1:im=np.clip(im*np.array(esc if hasattr(esc,'__len__') else [esc]*3),0,255).astype(np.uint8)
    b0=m._q(pos,(r,u,d),foc,W//2,H//2,1);mt=int(np.argmax(m.T[:,6]));L=[]
    for n,(x,y,z),g,o in gente:
        o=dict(o);alt=o.pop('alt',1.75);t=o.pop('tom',tom);q=np.array([x,y,z],float)-pos;zz=q@d;P=lambda v:((v@r)/(v@d)*foc*H+W/2,H/2-(v@u)/(v@d)*foc*H);cx,pe=P(q);to=P(q+np.array([0,0,alt]))[1]
        rr=np.array([r[0],r[1],0]);rr/=np.linalg.norm(rr);p=[np.array([x,y,z])+rr*s*.75*alt/1.75+np.array([0,0,h]) for s,h in((-1,0),(1,0),(1,2.15*alt/1.75),(-1,2.15*alt/1.75))];tri=np.array([np.r_[p[0],p[1],p[2]],np.r_[p[0],p[2],p[3]]],np.float32)
        m.atores([(tri,np.full(2,mt,np.int32))]);b1=m._q(pos,(r,u,d),foc,W//2,H//2,1);m.atores([])
        df=(np.abs(b1.astype(int)-b0).max(2)>5).astype(np.uint8);df=cv2.morphologyEx(df,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));ct,_=cv2.findContours(1-df,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE);[cv2.drawContours(df,[k],-1,1,-1) for k in ct if cv2.contourArea(k)<W*H/4*.012]
        yb=int(pe/2)-3
        if 4<yb<H//2:df[yb:min(H//2,yb+int((pe-to)*.05))]=df[max(0,yb-4):yb].max(0)
        L.append((zz,n,g,o,cx,pe,pe-to,cv2.GaussianBlur(cv2.resize(df,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32),(0,0),.8),t))
    for zz,n,g,o,cx,pe,h,vis,t in sorted(L,key=lambda q:-q[0]):
        p=spr(n,g,o);k=h/560/3;M=np.float32([[k,0,cx-190*3*k],[0,k,pe-660*3*k]]);p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if k<.5 else cv2.INTER_LINEAR)
        A=p[...,3].astype(np.float32)/255;c=p[...,:3].astype(np.float32)*np.array(t,np.float32);s=max(2,int(h*.007));ch=(A>.6).astype(np.float32);sh=np.roll(ch,s*lado,1);rm=cv2.GaussianBlur(ch*(1-sh),(0,0),1.2)[...,None]*.75
        c=c*(1-rm)+np.array(aro,np.float32)*rm;A=(A*vis)[...,None];im=(im*(1-A)+c*A).astype(np.uint8)
    if pos2:im=pos2(im)
    cv2.imwrite(EQ+'st/'+saida+'.png',im);print(saida,flush=True);return im
