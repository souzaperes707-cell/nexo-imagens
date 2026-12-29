import cv2,numpy as np,json,subprocess,sys,math,os
from palco import poli
from escada import ESQ,DIR,degraus,Y,NMAX,interp
F=24;DUR=18;N=F*DUR;S=1920/1671;W,H=1920,1080;VE=1.25   # degraus por segundo
alt=lambda y:float(np.interp(y,[600,650,765,880,960,1060],[232,258,335,505,610,760]))
altesc=lambda y:float(np.interp(y,[172,262,415,630],[168,186,218,252]))
rng=np.random.default_rng(5)
corr=lambda x:float(np.interp(x,[180,300,560,880,1180,1400,1500],[196,216,243,250,246,216,196]))  # chao do corredor de cima
# ---- volta completa: chao -> sobe -> corredor -> desce -> chao
nE,nD=NMAX(ESQ),NMAX(DIR);TS=nD/VE;TD=nE/VE;VCH=.47
P1=[(382,634),(470,652),(640,662),(1130,662),(1290,654),(1376,640)];P3=[(1496,186),(1440,208),(1330,226),(1180,246),(880,250),(560,243),(340,221),(262,206),(205,186)]
def comp(P):
    d=[0.]
    for a,b in zip(P,P[1:]):d.append(d[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    return d
C1,C3=comp(P1),comp(P3);V1=VCH*255;V3=VCH*165;T1=C1[-1]/V1;T3=C3[-1]/V3;VOLTA=T1+TS+T3+TD
def pol(P,C,s):return float(np.interp(s,C,[p[0] for p in P])),float(np.interp(s,C,[p[1] for p in P]))
def esc(E,t,tb,sobe):
    n=nD if E is DIR else nE;tot=n/VE;u=(t-tb)*VE;fase=(t*VE)%1
    q=n-u if sobe else u
    # encosta no degrau mais proximo, sem escorregar
    alvo=(0-fase if sobe else fase);k=round(q-.5-alvo)+alvo+.5 if False else q
    y=Y(E,max(0,q));return (interp(E['a'],y)+interp(E['b'],y))/2,y
def encaixa(tb,sobe):  # hora de embarque em que a pessoa cai no meio do piso
    n=nD if sobe else nE
    # sobe: q=n-(t-tb)VE ; degrau i+fase, fase=-(t VE)%1 -> n+tb*VE inteiro+.17 | desce: q=(t-tb)VE ; -tb*VE inteiro+.17
    a=(n+tb*VE-.17) if sobe else (-tb*VE-.17);d=a-round(a);return tb-d/VE if sobe else tb+d/VE
def volta(t,ini):
    tb=(ini);k=math.floor((t-tb)/VOLTA);t0=tb+k*VOLTA;s=t-t0
    # tempos encaixados
    ts=encaixa(t0+T1,True);te=ts+TS;td=encaixa(te+T3,False);tf=td+TD
    if t<ts:
        a=(t-t0)/(ts-t0);x,y=pol(P1,C1,a*C1[-1]);g=90 if a<.9 else 90+70*(a-.9)/.1
        if a<.06:g=40+50*a/.06
        return x,y,alt(y),g,'anda','chao'
    if t<te:x,y=esc(DIR,t,ts,True);return x,y,altesc(y),160,'para','sobe'
    if t<td:
        a=(t-te)/(td-te);x,y=pol(P3,C3,a*C3[-1]);g=270
        if a<.05:g=160+110*a/.05
        if a>.95:g=270+130*(a-.95)/.05
        return x,y,float(np.interp(y,[186,250],[170,160])),g%360,'anda','cima'
    x,y=esc(ESQ,t,td,False);return x,y,altesc(y),40,'para','desce'
A=[]
ELENCO=['teal','amarela','negroA','rosa','azul','verde','pretoB','loira','senhorC','negraR','verm','roxa'];SAC=['#ee5a9c','#f5c52a','#2f73d0','#f4f2ee','#b98a4a',None,'#e2403c',None,'#3f8f55','#8d6bd6']
off=np.arange(12)*VOLTA/12+rng.uniform(-1.1,1.1,12)
for i,n in enumerate(ELENCO):A.append(dict(n=n,tipo='volta',ini=-float(off[i])-3.0,ex='sorriso' if i%3 else 'neutro',sac={} if SAC[i%10] is None else {('-1' if i%2 else '1'):SAC[i%10]},fs=rng.uniform()))
# andam no sentido contrario ou em outras faixas: x inicial, y, direcao, velocidade relativa, atraso
def reta(n,x,y,d,v,ex='sorriso',sac={},k=1.,cima=0):A.append(dict(n=n,tipo='reta',x=x,y=y,d=d,v=v,ex=ex,sac=sac,k=k,cima=cima,fs=rng.uniform()))
reta('roxa',1385,770,1,.92,'sorriso',{'-1':'#f4f2ee','1':'#ee5a9c'});reta('verm',1275,752,1,.92,'sorriso',{'-1':'#2f73d0'},.70)
reta('negraR',-150,778,1,1.0,'neutro',{'1':'#f5c52a'});reta('neto',-262,768,1,1.0,'sorriso',{},.66)
reta('azul',1790,690,-1,1.05,'neutro',{'-1':'#b98a4a'});reta('menina',1905,684,-1,1.05,'sorriso',{'1':'#ee5a9c'},.68);reta('senhorC',2420,692,-1,.8,'neutro')
reta('loira',480,694,-1,1.0,'sorriso',{'1':'#e2403c'})
reta('rosa',-480,694,1,.95,'neutro',{'1':'#8d6bd6'})
reta('loira',-1010,774,1,1.0,'sorriso',{'1':'#e2403c'});reta('menina',-1125,766,1,1.0,'sorriso',{'-1':'#f5c52a'},.68)
reta('teal',2700,690,-1,.95,'sorriso',{'-1':'#2f73d0'});reta('verde',2960,694,-1,1.0,'sorriso',{'1':'#f4f2ee'});reta('homemV',2150,775,-1,1.,'neutro',{'1':'#b98a4a'})
reta('pretoB',1120,0,1,1.05,'sorriso',{'1':'#2f73d0'},1,1);reta('verde',330,0,1,.95,'sorriso',{'-1':'#e2403c'},1,1);reta('teal',560,0,1,1.1,'neutro',{},1,1)
# ---- ROUPAS: ninguem repete. Cada figurante recebe camisa, calca, manga, estampa e cabelo proprios
CAMISA=['#1f8a92','#f0c23a','#c8323a','#e85aa0','#2f63c8','#4aa565','#e9e4d8','#9a6bd0','#8a6a45','#f08a3c','#2b3550','#7fb8d8','#b5d06a','#7a2f45','#f4f2ee','#5a6b3a','#ef8f86','#3a3a42','#4fc0a8','#d9a441','#5b4a9c','#a8483a','#cfd6de','#e06a3a','#286a4a','#d78fc0','#93a7b8','#6b4a34','#f3dc8a','#1c4f7a']
CALCA=['#27355f','#5b5650','#33404f','#8a7a5e','#4a5f8a','#2a2a30','#6b3f4a','#3f5a4a','#b9ae98','#51628f']
CAB=['#4a3024','#1d1512','#c99a4b','#7a4c33','#c9c4bb','#2b1d16','#a0522d','#5a3a28','#8b8078']
LIS=[None,None,'#ffffff',None,None,'#2b3550',None,'#f0c23a',None,None,'#c8323a',None]
def veste():
    usados=set()
    for i,a in enumerate(A):
        c=CAMISA[i%len(CAMISA)];k=dict(roupa=c,roupa2=c,calca=CALCA[(i*7+i//10)%10],curta=0 if i%4==2 else 1)
        if a['n'] not in('negroA','negraR','pretoB','neto'):k['cabelo']='#c9c4bb' if a['n']=='senhorC' else CAB[(i*4+1)%9]
        if a.get('k',1)<.9 and k.get('cabelo') in('#c9c4bb','#8b8078'):k['cabelo']='#5a3526'   # crianca nunca grisalha
        l=LIS[(i*5)%12]
        if l and l!=c:k['listra']=l
        k={x:y for x,y in k.items() if y is not None};a['look']=k;t=(k['roupa'],k.get('listra'));assert t not in usados,t;usados.add(t)
    # sacola tambem nao repete a cor da camisa
    for a in A:
        for s_,c in list(a['sac'].items()):
            if c==a['look']['roupa']:a['sac'][s_]='#f4f2ee' if c!='#f4f2ee' else '#2f73d0'
veste()
def estado(a,t):
    if a['tipo']=='volta':x,y,h,g,modo,onde=volta(t,a['ini']);v=1.
    else:
        if a['cima']:
            x=a['x']+a['v']*V3*t
            if x>1440:return None
            y=corr(x)-9;h=156.;onde='cima'
        else:y=a['y'];h=alt(y)*a['k'];x=a['x']+a['d']*a['v']*VCH*alt(y)*t;onde='chao'
        g=90 if a['d']>0 else 270;modo='anda';v=a['v']/a['k']**.0
        if x<-200 or x>1870:return None
    # passos por segundo coerentes com o deslocamento: 1 ciclo = .71 m, altura 1.75 m
    cad=VCH*1.75/.71*v/(a.get('k',1)**.9)
    f=((t*cad+a['fs'])%1) if modo=='anda' else .2
    return x,y,h,g,modo,onde,f
def familia(t):
    a=t/14.2;e=a**1.25;y=705+(1075-705)*e;h=alt(y)*1.0;x=335-190*e;return x,y,h
def chave(n,g,f,o):return f"{n}_{int(g)}_{f}_"+str(abs(hash(json.dumps(o,sort_keys=True)))%10**8)
PED={}
def pede(n,g,f,o,h):
    gg=(int(round(g/2)*2) if n[-1]=="!" else int(round(g/10)*10))%360;ff=int(f*24)%24
    if o.get('passo')==0:ff=5
    k=(n,gg,ff,json.dumps(o,sort_keys=True));PED[k]=max(PED.get(k,0),h*S);return k
def quadro_lista(i):
    t=i/F;L=[]
    for j,a in enumerate(A):
        e=estado(a,t)
        if e is None:continue
        x,y,h,g,modo,onde,f=e;o=dict(ex=a['ex'],sac=a['sac'],look=a['look'])
        if modo=='para':o.update(passo=0,bal=0)
        if (t+j*.77)%3.1<.12:o['blink']=1
        L.append((onde,y,x,h,pede(a['n'],g,f,o,h)))
    x,y,h=familia(t)
    if y<1066:
        cad=1.02;f=(t*cad)%1;bl=1 if t%3.3<.12 else 0
        L.append(('chao',y,x,h,pede('homemV',-8%360,f,dict(ex='sorriso',sac={'-1':'#3f8f55'},mao={'1':[106,6,-200]},blink=bl),h)))
        hb=h*.60;L.append(('chao',y+1,x+h*(106/560)+hb*(122/560)-2,hb,pede('menino',-6%360,(t*cad*1.5+.3)%1,dict(ex='sorriso',mao={'-1':[-120,6,-314]},sac={'1':'#f5c52a'},blink=1 if (t+1)%2.9<.12 else 0),hb)))
    # protagonistas parados: respiram, piscam e se olham de leve
    s=lambda a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
    gr=10*(s(3.6,4.4)-s(7.2,8.0))-10*(s(11.5,12.3)-s(14.4,15.2));gh=-10*(s(4.6,5.4)-s(8.4,9.2))+10*(s(12.4,13.2)-s(15.6,16.4))
    for n,x,g,c,sd,q in(('rafael',772,gr,'#1f3f7a','-1',0),('helena',1003,gh,'#d8322f','1',1.3)):
        o=dict(ex='firme' if n=='rafael' else 'preocupado',passo=0,bal=0,carrinho=1,sac={sd:c});
        if (t+q)%2.9<.13:o['blink']=1
        L.append(('chao',868+(n=='helena'),x,512*(1+.0035*math.sin(t*1.9+q)),pede(n+'!',g,.2,o,520)))
    return L
if __name__=='__main__':
    T=[quadro_lista(i) for i in range(N)]
    print(len(PED),'desenhos; volta',round(VOLTA,1),T1,TS,T3)
    json.dump([[k[0].strip('!'),k[1],k[2],json.loads(k[3]),h] for k,h in PED.items()],open('pedidos.json','w'))
