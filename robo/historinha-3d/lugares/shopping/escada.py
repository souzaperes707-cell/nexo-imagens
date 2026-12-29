import cv2,numpy as np
from palco import poli,lin
def interp(L,y):ys=[p[1] for p in L];return float(np.interp(y,ys,[p[0] for p in L]))
# bordas da faixa de degraus (x,y) de cima para baixo
ESQ=dict(a=[(172,172),(222,300),(268,430),(312,560),(330,628)],b=[(236,172),(300,300),(362,430),(425,560),(452,612)],y0=172,y1=622)
DIR=dict(a=[(1452,182),(1418,300),(1384,430),(1330,560),(1304,632)],b=[(1541,160),(1516,300),(1491,430),(1462,560),(1446,640)],y0=172,y1=636)
R,D0=1.052,21.
def Y(E,u):return E['y0']+D0*(R**u-1)/(R-1)*(1. if E is DIR else .97)
def NMAX(E):
    return np.log((E['y1']-E['y0'])/(D0*(1. if E is DIR else .97))*(R-1)+1)/np.log(R)
def degraus(im,E,fase):
    n=NMAX(E);H,W=im.shape[:2];x0,x1=int(min(p[0] for p in E['a']))-6,int(max(p[0] for p in E['b']))+6
    m=np.zeros((H,W),np.uint8);A=[(interp(E['a'],y),y) for y in range(E['y0'],E['y1']+1,6)]+[(E['a'][-1][0],E['y1'])];B=[(interp(E['b'],y),y) for y in range(E['y0'],E['y1']+1,6)]+[(E['b'][-1][0],E['y1'])]
    cv2.fillPoly(m,[np.array(A+B[::-1],np.int32)],255,cv2.LINE_AA)
    c=im.copy();poli(c,A+B[::-1],(38,34,42))
    for i in range(-2,int(n)+3):
        u=i+fase;ya,yb=Y(E,max(0,u)),Y(E,max(0,u+1))
        if ya>E['y1'] or yb<=E['y0']+1:continue
        h=yb-ya;t=ya+h*.34;k=np.clip((ya-E['y0'])/(E['y1']-E['y0']),0,1);q=lambda y:(interp(E['a'],y)-1,interp(E['b'],y)+1)
        (l0,r0),(l1,r1),(l2,r2)=q(ya),q(t),q(yb);cl=lambda a,z:tuple(int(a[j]+(z[j]-a[j])*k) for j in range(3))
        poli(c,[(l0,ya),(r0,ya),(r1,t),(l1,t)],cl((74,68,78),(98,90,100)))          # piso do degrau
        poli(c,[(l1,t),(r1,t),(r2,yb),(l2,yb)],cl((46,42,50),(62,56,64)))              # frente do degrau
        lin(c,[(l1,t),(r1,t)],cl((120,110,122),(168,154,164)),1 if k<.4 else 2)
        for z in range(1,9):xa,xb=l1+(r1-l1)*z/9,l2+(r2-l2)*z/9;lin(c,[(xa,t+2),(xb,yb-1)],cl((40,36,44),(54,48,56)),1)
    a=(cv2.GaussianBlur(m,(0,0),.7)/255.)[...,None];im[:]=(im*(1-a)+c*a).astype(np.uint8)
def estrutura(im):
    """refaz a lateral da escada da esquerda, que estava atras do homem"""
    cl,cm,ce=(222,208,212),(176,164,176),(128,118,132)
    poli(im,[(112,122),(150,170),(178,235),(222,360),(268,500),(300,600),(330,640),(262,640),(205,560),(150,360),(112,276)],cl)
    poli(im,[(112,276),(150,360),(205,560),(262,640),(250,640),(196,568),(140,365),(108,280)],ce)
    lin(im,[(112,276),(150,360),(205,560),(262,640)],(110,98,112),2)
    a=[(118,122),(142,130),(172,176),(222,300),(268,430),(312,560),(336,630)]
    poli(im,[(150,150),(172,172),(222,300),(268,430),(312,560),(334,628),(318,634),(292,566),(246,436),(200,306),(150,180)],cm)
    lin(im,[(146,160),(196,306),(243,436),(289,568),(316,640)],(100,90,104),2)
    lin(im,[(110,121),(128,124),(140,140),(192,290),(240,424),(286,556),(306,622),(322,640)],(30,26,34),9)
    lin(im,[(113,119),(130,122),(143,138),(195,288),(243,422),(289,554)],(92,86,98),2)
if __name__=='__main__':
    import torch
    im=cv2.imread('v2.png')
    m=np.zeros(im.shape[:2],np.uint8);f=lambda *p:cv2.fillPoly(m,[np.array(p,np.int32)],255)
    f((425,770),(535,770),(545,941),(425,941));f((190,885),(300,885),(290,941),(190,941));f((345,885),(425,885),(425,941),(345,941));f((1280,555),(1318,555),(1318,720),(1275,720));f((1350,715),(1480,715),(1480,850),(1350,850));f((1490,745),(1640,745),(1640,810),(1490,810));f((135,560),(262,560),(330,650),(520,650),(520,770),(135,770))
    exec(open('limpa.py').read().split("m=cv2.dilate")[1].split("o=lama")[0].split('\n',1)[1],globals().update(H=im.shape[0],W=im.shape[1]) or globals())
    m2=m.copy();im=lama(im,m2);estrutura(im);cv2.imwrite('fundo.png',im)
    t=im.copy();degraus(t,ESQ,.3);degraus(t,DIR,.3);cv2.imwrite('t.png',t);print(NMAX(ESQ),NMAX(DIR))
