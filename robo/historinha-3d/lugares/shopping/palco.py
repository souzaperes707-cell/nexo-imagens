import cv2,numpy as np
o=cv2.imread('limpo.png');b=cv2.imread('base.png');H,W=o.shape[:2]
def poli(im,p,c,l=None,e=1):
    q=(np.array(p,np.float32)*16).round().astype(np.int32);cv2.fillPoly(im,[q],c[::-1],cv2.LINE_AA,4)
    if l:cv2.polylines(im,[q],True,l[::-1],e,cv2.LINE_AA,4)
def lin(im,p,c,e):cv2.polylines(im,[(np.array(p,np.float32)*16).round().astype(np.int32)],False,c[::-1],e,cv2.LINE_AA,4)
# ---- vitrine atras da arvore e lado esquerdo da ilha
v=o.copy();poli(v,[(668,335),(1104,335),(1104,585),(668,585)],(250,214,160))
gr=np.linspace(0,1,250)[:,None,None];v[335:585,668:1104]=(np.array([176,222,252])*(1-gr)+np.array([140,196,240])*gr).astype(np.uint8)
for x in(760,):poli(v,[(x,352),(x+9,352),(x+9,585),(x,585)],(86,74,82))
poli(v,[(668,560),(1104,560),(1104,600),(668,600)],(226,196,184))
hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);verde=((hsv[...,0]>28)&(hsv[...,0]<62)&(hsv[...,1]>120)&(hsv[...,2]<225)).astype(np.uint8)*255
base_ok=cv2.imread('mask.png')==0
ilha=np.zeros((H,W),np.uint8)
g=np.zeros((H,W),np.uint8);cv2.fillPoly(g,[np.array([(700,330),(700,280),(760,200),(870,165),(980,210),(1050,300),(1040,350),(990,380),(760,380),(715,362)])],255);copa=cv2.bitwise_and(cv2.morphologyEx(verde,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),g)
tr=np.zeros_like(g);cv2.fillPoly(tr,[np.array([(826,340),(838,336),(862,368),(872,318),(884,318),(890,372),(930,336),(945,342),(900,400),(888,440),(890,520),(862,520),(868,430),(860,395)])],255)
ban=np.zeros_like(g);cv2.fillPoly(ban,[np.array([(885,590),(1100,585),(1176,580),(1177,628),(1140,640),(1150,650),(1195,655),(1254,672),(1256,712),(1238,725),(1238,760),(1162,762),(1160,740),(885,742)])],255)
arb=np.zeros_like(g);cv2.fillPoly(arb,[np.array([(885,495),(900,505),(945,540),(945,590),(1050,585),(1050,530),(1110,525),(1160,560),(1155,585),(885,592)])],255);arb=cv2.bitwise_and(arb,cv2.morphologyEx(verde,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)))
arb2=np.zeros_like(g);cv2.fillPoly(arb2,[np.array([(1070,640),(1200,640),(1200,690),(1070,690)])],255);arb2=cv2.bitwise_and(arb2,cv2.morphologyEx(verde,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)))
dir_=cv2.max(cv2.max(ban,arb),arb2)
C=885
esp=cv2.flip(o,1);me=cv2.flip(dir_,1);d=2*C-(W-1);M=np.float32([[1,0,d],[0,1,0]]);esp=cv2.warpAffine(esp,M,(W,H));me=cv2.warpAffine(me,M,(W,H))
ilha=cv2.max(cv2.max(dir_,me),cv2.max(copa,tr))
# arbustos do meio: completa a fileira
def cola(dst,mk,x0,y0,x1,y1,dx,dy,k=1.,fl=0):
    a=o[y0:y1,x0:x1];m=verde[y0:y1,x0:x1];m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    if fl:a,m=a[:,::-1],m[:,::-1]
    a=cv2.resize(a,None,fx=k,fy=k);m=cv2.GaussianBlur(cv2.resize(m,None,fx=k,fy=k),(0,0),.8);h,w=m.shape;A=(m/255.)[...,None];dst[dy:dy+h,dx:dx+w]=(dst[dy:dy+h,dx:dx+w]*(1-A)+a*A).astype(np.uint8);mk[dy:dy+h,dx:dx+w]=np.maximum(mk[dy:dy+h,dx:dx+w],m)
v2=v.copy()
f=lambda im,src,m:(im*(1-(cv2.GaussianBlur(m,(0,0),.9)/255.)[...,None])+src*(cv2.GaussianBlur(m,(0,0),.9)/255.)[...,None]).astype(np.uint8)
v2=f(v2,o,cv2.max(copa,tr));v2=f(v2,esp,me);v2=f(v2,o,dir_)
poli(v2,[(690,628),(1090,628),(1090,662),(690,662)],(205,150,120))
for x,k,fl in((640,1.05,0),(735,.95,1),(800,.95,0),(900,.95,1),(960,1.0,1)):cola(v2,ilha,1050,525,1160,583,x,528 if k>1 else 532,k,fl)
for x,fl in((690,1),(770,0),(950,1),(1010,0)):cola(v2,ilha,1070,640,1200,692,x,640,1.,fl)
cv2.rectangle(ilha,(690,600),(1090,740),255,-1)
v2=np.where(base_ok&(cv2.dilate(cv2.imread('mask.png'),np.ones((3,3)))==0),np.where(ilha[...,None]>0,v2,o),v2) if 0 else v2
# fora da ilha e da vitrine mantem o limpo
z=np.zeros((H,W),np.uint8);cv2.rectangle(z,(668,335),(1104,600),255,-1);z=cv2.max(z,ilha);v2=f(o,v2,z)
b0=(cv2.dilate((cv2.imread('mask.png')[...,0]>0).astype(np.uint8),np.ones((5,5)))==0);jan=np.zeros((H,W),bool);jan[335:532,668:1104]=True;arv=cv2.dilate(cv2.max(copa,tr),np.ones((3,3)))>0;b0&=~(jan&~arv);v2[b0]=b[b0]
tt=np.zeros((H,W),np.uint8);tt[600:636,642:664]=255;v2=cv2.inpaint(v2,tt,5,cv2.INPAINT_TELEA)
# reflexo solto que sobrou da limpeza na direita
v2[545:655,1262:1318]=v2[545:655,1262:1318]
if __name__=="__main__":cv2.imwrite("v2.png",v2);cv2.imwrite("ilha.png",ilha)
