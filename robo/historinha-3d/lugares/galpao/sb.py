from palco3d import *
P0=dict(passo=0,bal=0)
m=motor.Motor(cena(0,(1.2,66),True),'noite')
foto(m,(-1.8,48.5,.75),(.6,66,1.7),48,[],'1',esc=(.80,.72,.70))
c=cena(0,(VX,VY),False);m=motor.Motor(c,'noite')
foto(m,(VX-2.7,VY-3.2,.42),(VX-.8,VY-1.75,.55),44,[],'2',esc=(.70,.66,.66))
foto(m,(VX+3.4,VY-2.2,.20),(VX+1.0,VY-1.5,.03),20,[('nando',(VX+1.45,VY-1.6,-.05),35,dict(fase=.02,passo=.9))],'3',tom=(.80,.74,.70),esc=(.82,.76,.74))
G=[('nando',(1.0,49.4,-.05),0,dict(fase=.1,ex='sorriso')),('vargas',(-.1,48.7,-.05),0,dict(fase=.55,ex='firme')),('maira',(1.95,50.3,-.05),0,dict(fase=.3,ex='neutro')),('rafaelJ',(.35,50.8,-.05),0,dict(fase=.8,ex='firme')),('helena',(-.75,50.7,-.05),0,dict(fase=.4,ex='preocupado')),('davi',(-1.18,49.6,-.05),0,dict(fase=.7,ex='firme'))]
foto(m,(.4,42.6,1.3),(.4,50,1.25),56,G,'4',tom=(.80,.73,.70),esc=(.80,.72,.70))
L=[('vargas',(1.0,45.0,-.05),dict(fase=.0,ex='firme')),('nando',(1.9,45.8,-.05),dict(fase=.35,ex='sorriso')),('helena',(1.0,46.6,-.05),dict(fase=.6,ex='preocupado')),('rafaelJ',(1.9,47.4,-.05),dict(fase=.85,ex='firme')),('maira',(1.0,48.2,-.05),dict(fase=.2)),('davi',(1.9,49.0,-.05),dict(fase=.5,ex='firme'))]
foto(m,(-13,47.0,1.4),(1,47.0,1.3),34,[(n,p,90,o) for n,p,o in L],'5',tom=(.80,.73,.70),esc=(.80,.72,.70))
m=motor.Motor(cena(1.95,(VX,VY),False),'noite')
K=[('nando',(-.2,43.2,-.05),180,dict(passo=0,bal=0,mao={'1':[84,20,-455],'-1':[-84,20,-455]})),('vargas',(1.15,44.4,-.05),180,P0),('maira',(-1.45,44.6,-.05),180,P0),('helena',(-.65,45.3,-.05),180,P0),('rafaelJ',(.45,45.4,-.05),180,P0),('davi',(1.7,45.6,-.05),165,P0)]
foto(m,(.1,53.8,1.6),(.1,42,2.3),46,K,'6',tom=(.80,.73,.70),esc=(.80,.72,.70))
m=motor.Motor(cena(.55,(VX,VY),False),'noite')
D=[('vargas',(.35,41.1,0),180,dict(passo=0,bal=0,mao={'1':[58,30,-215],'-1':[-58,30,-215]})),('nando',(-1.15,38.6,0),10,dict(fase=.1,ex='firme')),('maira',(-.35,37.9,0),0,dict(fase=.3)),('helena',(1.62,40.6,0),0,dict(fase=.7,ex='preocupado')),('rafaelJ',(.75,38.7,0),350,dict(P0,ex='firme')),('davi',(1.75,38.6,0),340,dict(fase=.2,ex='firme'))]
foto(m,(.2,29.6,1.45),(.2,42,1.75),46,[(n,p,g,dict(o,tom=(.30,.23,.22))) for n,p,g,o in D],'7',esc=(.44,.36,.34),aro=(255,190,130))
m=motor.Motor(cena(0,None,False),'noite')
foto(m,(-4.6,21.6,2.0),(-4.75,33,1.02),46,[('maira',(-4.9,32.3,0),0,dict(P0)),('rafaelJ',(-6.1,32.7,0),20,dict(P0,ex='firme')),('helena',(-3.7,32.8,0),340,dict(P0,ex='preocupado')),('nando',(-2.95,31.7,0),325,dict(P0,ex='sorriso')),('davi',(-6.6,31.7,0),35,dict(P0,ex='firme')),('vargas',(-5.4,36.2,0),0,dict(P0,ex='firme'))],'8',tom=(.93,.93,.96),aro=(130,215,255))
foto(m,(-4.75,29.9,1.45),(-4.95,32.3,1.40),34,[('maira',(-4.9,32.3,0),0,dict(P0,talk=.5)),('rafaelJ',(-5.75,33.4,0),15,dict(P0,ex='firme')),('helena',(-4.05,33.5,0),345,dict(P0,ex='surpresa'))],'9',tom=(1.0,.90,.82),aro=(255,220,150))
