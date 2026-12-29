from filme import *
def prep():
    global G,IL,POT,VID,CAN,SPR
    f=cv2.imread('fundo.png');b=cv2.imread('base.png');o=f
    # vao cinza ao lado da escada esquerda: vitrine e piso
    poli(f,[(142,366),(196,568),(200,548),(145,548)],(247,212,166));poli(f,[(145,548),(192,548),(250,640),(262,652),(145,652)],(229,199,188))
    poli(f,[(112,276),(150,360),(205,560),(262,640),(250,640),(196,568),(140,365),(108,280)],(128,118,132))
    for x in(0,):pass
    G=f
    hs=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);ver=((hs[...,0]>24)&(hs[...,0]<66)&(hs[...,1]>95)&(hs[...,2]<235)).astype(np.uint8)*255
    CAN=np.zeros(f.shape[:2],np.uint8)
    q=np.zeros_like(CAN);cv2.fillPoly(q,[np.array([(0,765),(60,775),(85,840),(105,890),(110,941),(0,941)]),np.array([(1535,941),(1560,860),(1620,780),(1671,775),(1671,941)])],255);CAN=cv2.bitwise_and(q,cv2.morphologyEx(ver,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)))
    cv2.fillPoly(CAN,[np.array([(60,888),(140,888),(181,905),(181,941),(0,941)]),np.array([(1410,880),(1480,862),(1575,850),(1600,941),(1420,941)])],255)
    POT=np.zeros_like(CAN);q=np.zeros_like(CAN);cv2.fillPoly(q,[np.array([(0,350),(132,350),(134,530),(0,530)])],255);POT=cv2.bitwise_and(q,cv2.morphologyEx(ver,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)));cv2.fillPoly(POT,[np.array([(22,524),(130,524),(124,640),(80,647),(34,642)])],255)
    # vidro do parapeito
    VID=np.zeros(f.shape[:2],np.float32);X=np.arange(1671);tp=np.interp(X,[256,480,700,885,1040,1290,1414],[152,178,192,194,191,173,155])
    for x in range(256,1415):t0=int(tp[x]);VID[t0:t0+54,x]=.42;VID[t0-3:t0+4,x]=1;VID[t0+50:t0+70,x]=1
    vs=cv2.bitwise_and(cv2.morphologyEx(ver,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),cv2.fillPoly(np.zeros_like(CAN),[np.array([(440,110),(536,110),(536,198),(440,198)]),np.array([(1176,106),(1272,106),(1272,196),(1176,196)])],255))
    cv2.fillPoly(vs,[np.array([(463,188),(520,188),(514,238),(470,238)]),np.array([(1197,186),(1256,186),(1249,237),(1204,237)])],255);VID=np.maximum(VID,vs.astype(np.float32)/255)
    IL=cv2.imread('ilha.png',0)
    U=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
    G=(cv2.resize(G,(W,H),interpolation=cv2.INTER_LANCZOS4));sh=cv2.GaussianBlur(G,(0,0),1.2);G=cv2.addWeighted(G,1.35,sh,-.35,0)
    IL,POT,CAN=[cv2.GaussianBlur(U(a),(0,0),.8).astype(np.float32)/255 for a in(IL,POT,CAN)];VID=U(VID)
    SPR={}
def main(ii):
    prep();im0=cv2.imread('fundo.png')
    P=[quadro_lista(i) for i in range(N)];ID={k:i for i,k in enumerate(PED)}
    def spr(k):
        if k not in SPR:
            p=cv2.imread(f'sp/{ID[k]}.png',-1);SPR[k]=p
        return SPR[k]
    def poe(fr,k,x,y,h,al=1.,flip=0,mk=None):
        p=spr(k);z=h*S/560*380/p.shape[1];Wp,Hp=p.shape[1],p.shape[0]
        ax,ay=x*S-190*h*S/560,y*S-620*h*S/560;x0,y0=int(math.floor(ax))-1,int(math.floor(ay))-1;w,hh=int(380*h*S/560)+4,int(680*h*S/560)+4
        M=np.float32([[z,0,ax-x0],[0,z,ay-y0]])
        if flip:p=p[::-1];ay=y*S-(680-620-0)*h*S/560;y0=int(math.floor(ay))-1;M=np.float32([[z,0,ax-x0],[0,z,ay-y0]])
        q=cv2.warpAffine(p,M,(w,hh),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR)
        a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+hh)
        if a1<=a0 or b1<=b0:return
        q=q[b0-y0:b1-y0,a0-x0:a1-x0].astype(np.float32);a=q[...,3:]/255*al
        if mk is not None:a=a*(1-mk[b0:b1,a0:a1,None])
        if flip:a=a*np.linspace(1,0,b1-b0)[:,None,None]
        rg=fr[b0:b1,a0:a1];fr[b0:b1,a0:a1]=(rg*(1-a)+q[...,:3]*a).astype(np.uint8)
    def sombra(fr,x,y,h,k=.24):
        rx,ry=int(h*S*.19),max(2,int(h*S*.026));x0,y0,x1,y1=int(x*S)-rx-8,int(y*S)-ry-8,int(x*S)+rx+8,int(y*S)+ry+8;a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if a1<=a0 or b1<=b0:return
        m=np.zeros((y1-y0,x1-x0),np.float32);cv2.ellipse(m,(rx+8,ry+8),(rx,ry),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),2.5)[b0-y0:b1-y0,a0-x0:a1-x0,None]*k;fr[b0:b1,a0:a1]=(fr[b0:b1,a0:a1]*(1-m)+np.array([60,40,50])*m).astype(np.uint8)
    def frente(fr,m):a=m[...,None];fr[:]=(fr*(1-a)+G*a).astype(np.uint8)
    # so as regioes que mudam, para nao refazer a tela toda
    def frenteR(fr,m,x0,y0,x1,y1):a=m[y0:y1,x0:x1,None];fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-a)+G[y0:y1,x0:x1]*a).astype(np.uint8)
    sc=lambda E:dict(a=[(p[0]*S,p[1]*S) for p in E['a']],b=[(p[0]*S,p[1]*S) for p in E['b']])
    for i in ii:
        t=i/F;fr=G.copy();sm=cv2.resize(G[int(150*S):int(660*S)],(1671,510)) if 0 else None
        for E,fs,x0,x1 in((ESQ,(t*VE)%1,150,480),(DIR,(-t*VE)%1,1280,1560)):
            # desenha em 2x e reduz para o degrau deslizar suave
            sub=np.zeros((941,1671,3),np.uint8);sub[:]=0
            esc_draw(fr,E,fs)
        L=P[i];chao=sorted([q for q in L if q[0]=='chao'],key=lambda q:q[1])
        for o_,y,x,h,k in sorted([q for q in L if q[0]=='cima'],key=lambda q:q[1]):poe(fr,k,x,y,h)
        frenteR(fr,VID,int(250*S),int(140*S),int(1420*S),int(275*S))
        for o_,y,x,h,k in sorted([q for q in L if q[0] in('sobe','desce')],key=lambda q:q[1]):sombra(fr,x,y,h,.3);poe(fr,k,x,y,h)
        for o_,y,x,h,k in chao:poe(fr,k,x,y,h,.13,1,IL if y<700 else None)
        fil=False;pot=False
        for o_,y,x,h,k in chao:
            if y>=645 and not pot:pot=True;frenteR(fr,POT,0,int(345*S),int(140*S),int(650*S))
            if y>=700 and not fil:fil=True;frenteR(fr,IL,int(490*S),int(160*S),int(1262*S),int(770*S))
            sombra(fr,x,y,h);poe(fr,k,x,y,h)
        frenteR(fr,CAN,0,int(760*S),int(200*S),H);frenteR(fr,CAN,int(1400*S),int(760*S),W,H)
        cv2.imwrite(f'fr4/{i:04d}.jpg',fr,[1,95])
        if i%48==0:print(i,flush=True)
def esc_draw(fr,E,fs):
    import escada
    y0,y1=E['y0'],E['y1'];xs=[p[0] for p in E['a']+E['b']];x0,x1=int(min(xs))-8,int(max(xs))+8
    # trabalha num recorte em resolucao cheia
    X0,Y0,X1,Y1=int(x0*S),int((y0-6)*S),int(x1*S)+1,int((y1+6)*S)+1;c=fr[Y0:Y1,X0:X1].copy()
    tr=lambda p:(p[0]*S-X0,p[1]*S-Y0);a=[tr(p) for p in E['a']];b=[tr(p) for p in E['b']];ip=lambda L,y:float(np.interp(y,[p[1] for p in L],[p[0] for p in L]))
    ya0,yb0=(y0*S-Y0),(y1*S-Y0);ys=list(np.arange(ya0,yb0,5))+[yb0];pol_=[(ip(a,y),y) for y in ys]+[(ip(b,y),y) for y in ys[::-1]];m=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(pol_)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    poli(c,pol_,(38,34,42));n=NMAX(E)
    for i in range(-2,int(n)+3):
        u=i+fs
        if u+1<0:continue
        A_,B_=Y(E,max(0,u))*S-Y0,Y(E,u+1)*S-Y0
        if A_>yb0:break
        h=B_-A_;t=A_+h*.34;k=float(np.clip((A_-ya0)/(yb0-ya0),0,1));cl=lambda p,q:tuple(int(p[j]+(q[j]-p[j])*k) for j in range(3))
        l0,r0,l1,r1,l2,r2=ip(a,A_)-1,ip(b,A_)+1,ip(a,t)-1,ip(b,t)+1,ip(a,B_)-1,ip(b,B_)+1
        poli(c,[(l0,A_),(r0,A_),(r1,t),(l1,t)],cl((78,72,82),(104,96,106)));poli(c,[(l1,t),(r1,t),(r2,B_),(l2,B_)],cl((48,44,52),(64,58,66)))
        for z in range(1,10):xa,xb=l1+(r1-l1)*z/10,l2+(r2-l2)*z/10;escada.lin(c,[(xa,t+2),(xb,B_-1)],cl((40,36,44),(54,48,56)),1)
        escada.lin(c,[(l1,t),(r1,t)],cl((126,116,128),(182,168,176)),1 if k<.35 else 2)
    q=(m/255.)[...,None];fr[Y0:Y1,X0:X1]=(fr[Y0:Y1,X0:X1]*(1-q)+c*q).astype(np.uint8)
if __name__=='__main__':
    a=sys.argv[1:];main([int(x) for x in a[1:]] if a[0]=='s' else range(int(a[0]),int(a[1])))
