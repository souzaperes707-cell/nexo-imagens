"""tempos da cena do galpao: junta as falas gravadas (falas.json) ou usa estimativa"""
import json,os
EQ='/home/claude/equipe/'
D=json.load(open(EQ+'falas.json')) if os.path.exists(EQ+'falas.json') else {k:dict(dur=d,quem=q,w=[]) for k,d,q in(('01',2.1,'davi'),('02',3.6,'nando'),('03',.6,'vargas'),('04',1.4,'nando'),('05',7.2,'rafaelJ'),('06',4.6,'nando'),('07',2.6,'helena'),('08',5.,'maira'),('09',3.2,'vargas'))}
d=lambda k:D[k]['dur']
S={};VO=[];t=0.
def corte(n,dur,*fal):
    global t
    S[n]=(round(t*24)/24,round((t+dur)*24)/24);[VO.append((S[n][0]+a,k,D[k]['quem'])) for a,k in fal];t=S[n][1]
corte('chega',max(3.9,d('01')+1.3),(.9,'01'))
corte('fuga',.2+d('02')+.2+d('03')+.3,(.2,'02'),(.2+d('02')+.2,'03'))
corte('roda',2.8)
corte('pe',1.7)
corte('frente',4.2)
corte('lado',3.4)
corte('porta',5.4)
corte('fecha',2.6+d('04')+.45,(2.6,'04'))
corte('luz',3.4+0,(1.25,'05'))
corte('rafa',max(1.5,d('05')+1.25-3.4+.3))
corte('nando',d('06')+.75,(.3,'06'))
corte('helena',d('07')+.55,(.25,'07'))
corte('maira',d('08')+.7,(.3,'08'))
corte('vargas',d('09')+.8,(.45,'09'))
corte('tela',4.4)
FIM=t
if __name__=='__main__':print(FIM);[print(k,v) for k,v in S.items()]
