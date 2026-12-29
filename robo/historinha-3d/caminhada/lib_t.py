import sys,math,cv2,numpy as np
sys.path[:0]=['/home/claude/cen/cenarios-pionopolis/scripts','/home/claude/cen'];import os;os.chdir('/home/claude/cen/cenarios-pionopolis/scripts')
from cena import abre
from traco import *
O='/home/claude/cen/'
def cola(bg,n,cx,pe,alt,tom=(.86,.80,.74),aro=(255,205,120),lado=1):
    p=cv2.imread(O+'b_'+n+'.png',-1);k=alt/(p.shape[0]*560/650);p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=p.shape[:2];y=int(pe-h*620/650);x=int(cx-w/2)
    a=p[...,3].astype(np.float32)/255;c=p[...,:3].astype(np.float32)*np.array(tom,np.float32)
    s=max(3,int(alt*.008));cheio=(a>.6).astype(np.float32);sh=np.roll(cheio,-s*lado,1);r=cv2.GaussianBlur(cheio*(1-sh),(0,0),1.5)[...,None]*.85;c=c*(1-r)+np.array(aro,np.float32)*r
    H,W=bg.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);A=a[y0-y:y1-y,x0-x:x1-x,None];bg[y0:y1,x0:x1]=(bg[y0:y1,x0:x1]*(1-A)+c[y0-y:y1-y,x0-x:x1-x]*A).astype(np.uint8)
def par(m,pos,alvo,fov):
    a=m.quadro(pos,alvo,fov,1080,1920,2);X=liso(m);b=m.bruto(pos,*m.eixo(pos,alvo),.5/math.tan(math.radians(fov)/2),1080,1920,2);b=cv2.LUT(b,np.clip((np.arange(256)/255)**.6*255,0,255).astype(np.uint8));m.X[:]=X
    return a,traco(a,b)
def sai(n,a,t,pers):
    cv2.imwrite(O+f'{n}_1print.png',a);cv2.imwrite(O+f'{n}_2traco.png',t);c=t.copy();pers(c);cv2.imwrite(O+f'{n}_3cena.png',c);print(n,flush=True)
