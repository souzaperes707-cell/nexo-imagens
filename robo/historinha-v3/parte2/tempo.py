import json,subprocess,wave,numpy as np,sys,os
B='/home/claude/sn/serie-nexo/hist05/';real=os.path.exists(B+'check.json');C=json.load(open(B+'check.json')) if real else {}
PK=json.load(open('pick.json')) if os.path.exists('pick.json') else {}
SEQ=[("n1","Abre o aplicativo do seu banco. Agora imagina… zero.",.25),("n2","O dinheiro sumiu. O boleto? Não.",.55),("n3","Em Pionópolis foi assim. Num minuto, o saldo estava lá. No outro, não estava mais.",.4),
("n4","A dona Marta abre a padaria todo dia. E todo dia, para um segundo na porta. Vai que hoje voltou?",.3),("n5","Não voltou.",.6),("n6","Ali perto, um casal fala baixinho, que é para a criança não ouvir.",.3),("p1","Eu falei que ia resolver.",.25),("m1","Resolver como?",.55),("p2","Ainda não sei.",.7),("n7","A criança ouviu.",.6),("n8","E você? Ia dizer o quê para o seu filho?",.6),("n9","Um ano depois, quase ninguém grita mais. Quase.",.35),("d1","Você acha que foi falha? Ou acha que alguém ganhou com isso?",.5),("n10","Se todo mundo perdeu… para onde foi o dinheiro?",.55),("n11","Continua.",0)]
VIN=1.7;t=.05;L=[];parts=[];boc={}
for i,(k,tx,gap) in enumerate(SEQ):
    cw=tx.split()
    if real:
        f=PK.get(k,f'{k}_t0.wav');W=C[f]['words'];a=max(0,W[0][1]-.06);b=W[-1][2]+.25;o=f'a_{k}.wav'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',B+f,'-af','afade=t=in:d=0.02,areverse,afade=t=in:d=0.07,areverse,loudnorm=I=-17:TP=-2','-ar','44100','-ac','1',o],check=True)
        w=wave.open(o);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);d=len(x)/44100;h=1470
        r=[float(np.sqrt((x[j*h:(j+1)*h]**2).mean()+1)) for j in range(len(x)//h)];m=np.percentile(r,92);boc[k]=[round(v/m,2) for v in r]
        ww=[(q[1]-a,q[2]-a) for q in W]
        if len(ww)!=len(cw):
            print('estimado',k,C[f]['text']);s0,s1=ww[0][0],ww[-1][1];wt=[len(q)+2 for q in cw];S=sum(wt);z=0;ww=[]
            for q in wt:ww.append((s0+(s1-s0)*z/S,s0+(s1-s0)*(z+q)/S));z+=q
        parts.append((o,None))
    else:
        d=len(cw)/2.5+.4;ww=[(.05+j*(d-.4)/len(cw),.05+(j+1)*(d-.4)/len(cw)) for j in range(len(cw))]
    if k=='n3':t+=VIN
    if real:parts[-1]=(o,t)
    L.append(dict(id=k,a0=t,t0=0 if i==0 else t-.1,s=t+ww[0][0],e=t+ww[-1][1],w=[[q,round(t+p[0],3),round(t+p[1],3)] for q,p in zip(cw,ww)]));t+=d+gap
tot=t+2.8;n3=[l for l in L if l['id']=='n3'][0];L.insert(2,dict(id='vin',a0=0,t0=n3['t0']-VIN,s=0,e=0,w=[]))
json.dump(dict(L=L,tot=tot,parts=parts),open('tempo.json','w'),ensure_ascii=False);json.dump(boc,open('bocas.json','w'))
print(' '.join(f"{l['id']}:{l['t0']:.1f}" for l in L),'total',round(tot,1))
