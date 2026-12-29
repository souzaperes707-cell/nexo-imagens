import cv2,numpy as np
OL=np.array([18,10,11],np.float32)
def liso(m):
    X=m.X.copy()
    for o0,w,h,k in m.I:
        me=X[o0:o0+w*h].reshape(-1,4).mean(0).astype(np.uint8);a=o0
        for _ in range(k):
            n=max(1,w)*max(1,h);m.X[a:a+n,:3]=me[:3];a+=n;w=max(1,w//2);h=max(1,h//2)
    return X
def bordas(im,a=38,b=105,mn=26):
    H,W=im.shape[:2];s=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);g=cv2.bilateralFilter(s,7,30,5);e=np.zeros(g.shape[:2],np.uint8)
    for k in range(3):e|=cv2.Canny(g[...,k],a,b)
    _,l,st,_=cv2.connectedComponentsWithStats(e,connectivity=8);ok=np.maximum(st[:,2],st[:,3])>=mn;ok[0]=False
    return (ok[l]*255).astype(np.uint8)
def traco(im,li,luz=1.15,lin=5,tex=.35):
    H,W=im.shape[:2];s=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);q=s
    for _ in range(4):q=cv2.bilateralFilter(q,9,34,8)
    h=cv2.cvtColor(q,cv2.COLOR_BGR2HSV).astype(np.float32);v=h[...,2]/255
    n=7;a=v*n;b=np.floor(a);f=np.clip((a-b-.5)/.3+.5,0,1);v=.65*(b+f)/n+.35*v
    h[...,2]=np.clip(v**.84*luz,0,1)*255;h[...,1]=np.clip(h[...,1]*1.18,0,255)
    c=cv2.resize(cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    g=im.astype(np.float32);c+=(g-cv2.GaussianBlur(g,(0,0),7))*tex
    e=cv2.resize(bordas(li),(W,H),interpolation=cv2.INTER_LINEAR);e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,lin-1),)*2));e=cv2.GaussianBlur(e,(0,0),1.3)
    p=np.linspace(.25,1,H)[:,None]  # linha mais leve no que esta longe (alto do quadro)
    e=(np.clip((e.astype(np.float32)/255-.35)/.3,0,1)*np.clip(.55+p*.45,0,1))[...,None]*.62
    return np.clip(c*(1-e)+OL*e,0,255).astype(np.uint8)
