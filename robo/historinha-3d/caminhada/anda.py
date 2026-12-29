import sys,json
exec(open('/home/claude/cen/lib_t.py').read())
import blender_lugares as B,motor
from voz import rd
W,H=720,1280;F=24;V='/home/claude/sn/serie-nexo/';A=V+'cap1/p05/'
VO=[(.9,'rafael',rd(A+'02r_t0.wav')),(7.55,'helena',rd(A+'03h_t1.wav')),(8.85,'rafael',rd(V+'vozes2/r_p8_s21_t0.wav'))]
C1,C2,FIM=7.1,12.45,18.6
def fala(q,t):
    for a,n,x in VO:
        if n==q and a<=t<a+len(x)/44100:
            i=int((t-a)*44100);r=np.sqrt((x[max(0,i-900):i+900]**2).mean());return 2 if r>.17 else 1 if r>.055 else 0
    return 0
SP={}
def spr(n):
    if n not in SP:SP[n]=cv2.imread(O+'sp/'+n+'.png',-1)
    return SP[n]
def ss(a,b,t):u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def cola2(bg,p,cx,pe,alt,vis,tom,aro,lado,flip=0):
    k=alt/(1040*560/650);p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    if flip:p=p[:,::-1]
    h,w=p.shape[:2];M=np.float32([[1,0,cx-w/2],[0,1,pe-h*620/650]]);p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR)
    a=p[...,3].astype(np.float32)/255;c=p[...,:3].astype(np.float32)*np.array(tom,np.float32);s=max(2,int(alt*.007));ch=(a>.6).astype(np.float32);sh=np.roll(ch,s*lado,1)
    r=cv2.GaussianBlur(ch*(1-sh),(0,0),1.2)[...,None]*.8;c=c*(1-r)+np.array(aro,np.float32)*r;a=(a*vis)[...,None];bg[:]=(bg*(1-a)+c*a).astype(np.uint8)
def main(i0,i1):
    exec("def arranca"+open('/home/claude/cen/cenarios-pionopolis/exemplos/teaser2_filme.py').read().split('def arranca')[1].split('def proj')[0],globals())
    c,_=B.avenida();B.comeca();B.veiculo('sedan',-7.0,-14,0,'#15171C',True);B.fecha();B.exporta(c)
    car=arranca(c,-8.4,-5.6,-17.5,-10.5,1.9);arranca(c,-5.4,-3.0,42,48,2.2);arranca(c,-8.6,-5.3,18,34,4.2);print('carro',len(car[0]),flush=True)
    c.gente=len(car[0])+40;m=motor.Motor(c,'noite');mt=int(np.argmax(m.T[:,6]));X=m.X.copy();liso(m);XL=m.X.copy();m.X[:]=X;cy=(car[0][:,1::3].min()+car[0][:,1::3].max())/2
    def quad(x,y,r,larg,alt,dd):  # placa vertical, virada para a camera
        a=np.array([x,y,0.]);r=np.array([r[0],r[1],0]);r/=np.linalg.norm(r);p=[a-r*larg,a+r*larg,a+r*larg+[0,0,alt],a-r*larg+[0,0,alt]];v=np.array([np.r_[p[0],p[1],p[2]],np.r_[p[0],p[2],p[3]]],np.float32);return v
    for i in range(i0,i1):
        t=i/F;v=.86
        if t<C1:
            y=57.5-v*t;R,Hh=(-11.03,y-.25),(-10.18,y);pos=np.array([-10.62+.10*np.sin(t*.7),y-4.9+.45*ss(0,6,t),1.30+.012*np.sin(t*7.7)]);al=np.array([-10.52,y+2,1.18]);fov=43;cy_=y+14.5-.75*t;vista='f'
        elif t<C2:
            y=50-v*(t-C1);R,Hh=(-11.0,y-.92),(-10.3,y);pos=np.array([-4.75,y-.38,1.25]);al=np.array([-10.6,y-.46,1.13]);fov=33;cy_=y+7.4-3.0*max(0,t-9.7);vista='l'
        else:
            u=t-C2;y=42-v*u;R,Hh=(-11.03,y-.25),(-10.18,y);e=ss(2.4,5.6,u);pos=np.array([-10.62+.5*e,y+4.6+2.1*e,1.34+1.9*e]);al=np.array([-10.5+.95*e,y-3,1.2-.25*e]);fov=44+12*e;cy_=y+1.5-1.9*min(u,3.2)-.55*max(0,u-3.2)+.0;vista='c'
        co=mexe(car,.0,cy_-cy);sh=[(-7.0,cy_+k,-.15,.95) for k in(-1.6,-.5,.5,1.6)];m.atores([co],sh)
        a=m.quadro(pos,al,fov,W,H,2,0,i);r,uu,d=m.eixo(pos,al);foc=.5/math.tan(math.radians(fov)/2);m.X[:]=XL;l=m.bruto(pos,r,uu,d,foc,W,H,1)
        l=cv2.LUT(l,np.clip((np.arange(256)/255)**.6*255,0,255).astype(np.uint8));im=traco(a,l,lin=3)
        b0=m._q(pos,(r,uu,d),foc,W//2,H//2,1);PP=[]
        for n,(x,yy) in(('rafael',R),('helena',Hh)):
            q=quad(x,yy,r,.62,1.98,d);m.atores([co,(q,np.full(2,mt,np.int32))],sh);b1=m._q(pos,(r,uu,d),foc,W//2,H//2,1);df=(np.abs(b1.astype(int)-b0).max(2)>6).astype(np.uint8)
            df=cv2.morphologyEx(df,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));ct,_=cv2.findContours(1-df,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE);[cv2.drawContours(df,[z],-1,1,-1) for z in ct if cv2.contourArea(z)<W*H/4*.02];vis=cv2.GaussianBlur(cv2.resize(df,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32),(0,0),.8)
            p=np.array([x,yy,0.])-pos;zz=p@d;px=lambda q:((q@r)/zz*foc*H+W/2,H/2-(q@uu)/zz*foc*H);cx,pe=px(p);to=px(p+np.array([0,0,1.75]))[1];PP.append((zz,n,cx,pe,pe-to,vis))
            # o pe e a sombra descem abaixo da placa: libera a faixa do chao
            yb=int(pe-4);
            if 0<yb<H:
                lin_=vis[max(0,yb-6):yb].mean(0) if yb>6 else 0;vis[yb:min(H,yb+int((pe-to)*.07))]=lin_
        m.X[:]=X
        for zz,n,cx,pe,al_,vis in sorted(PP,key=lambda q:-q[0]):
            f=int(((v*t/.71)+(.0 if n=='rafael' else .42))%1*24)%24;k=fala(n,t);bl=(t+(1.1 if n=='helena' else 0))%2.9<.12
            if vista=='c':s=f'{n}_c_{f}'
            else:
                ex={'rafael':'firme' if t<8.5 else 'preocupado','helena':'preocupado' if t<8 else 'surpresa'}[n];s=f'{n}_{vista}_{ex}_{3 if bl and not k else k}_{f}'
            cola2(im,spr(s),cx,pe,al_,vis,(.95,.88,.84),(150,215,255) if vista!='l' else (255,205,150),1 if vista!='c' else -1,vista=='l')
        cv2.imwrite(O+f'q4/{i:04d}.jpg',im,[1,96])
        if i%24==0:print(i,flush=True)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)==3 else [main(int(x),int(x)+1) for x in sys.argv[1:2]]
